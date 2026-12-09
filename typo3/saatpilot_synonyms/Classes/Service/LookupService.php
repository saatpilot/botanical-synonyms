<?php

declare(strict_types=1);

namespace SaatPilot\SaatpilotSynonyms\Service;

use SaatPilot\BotanicalSynonyms\Formatter;
use SaatPilot\BotanicalSynonyms\Lookup;
use SaatPilot\BotanicalSynonyms\LookupException;
use Symfony\Component\DependencyInjection\Attribute\Autowire;
use TYPO3\CMS\Core\Cache\Frontend\FrontendInterface;
use TYPO3\CMS\Core\Http\RequestFactory;

/**
 * Looks up plant names via the shared PHP library, using TYPO3's HTTP client and caching framework.
 *
 * Only the plant name is sent to api.catalogueoflife.org and api.gbif.org.
 */
final class LookupService
{
    private const FOUND_LIFETIME = 2592000; // 30 days
    private const MISS_LIFETIME = 259200;   // 3 days

    public function __construct(
        private readonly RequestFactory $requestFactory,
        #[Autowire(service: 'cache.saatpilot_synonyms')]
        private readonly FrontendInterface $cache,
    ) {
    }

    /**
     * @return array<string, mixed>
     *
     * @throws LookupException
     */
    public function lookup(string $name): array
    {
        $query = Lookup::normalizeQueryName($name);
        if ($query === '') {
            return ['found' => false, 'query' => $name];
        }
        $cacheKey = 'taxon_' . sha1(mb_strtolower($query));
        $cached = $this->cache->get($cacheKey);
        if (is_array($cached)) {
            return $cached;
        }
        $record = (new Lookup($this->fetch(...)))->lookup($query);
        $this->cache->set($cacheKey, $record, ['saatpilot_synonyms'], !empty($record['found']) ? self::FOUND_LIFETIME : self::MISS_LIFETIME);
        return $record;
    }

    /**
     * @param array<string, mixed> $record
     */
    public function renderHtml(array $record, string $mode = 'both', string $language = 'en', int $limit = 0): string
    {
        $mode = in_array($mode, ['synonyms', 'vernacular', 'both'], true) ? $mode : 'both';
        return Formatter::html($record, $mode, Formatter::normalizeLang($language), max(0, $limit));
    }

    private function fetch(string $url): mixed
    {
        $response = $this->requestFactory->request($url, 'GET', [
            'headers' => ['Accept' => 'application/json', 'User-Agent' => \SaatPilot\BotanicalSynonyms\HttpFetcher::USER_AGENT],
            'timeout' => 15,
        ]);
        return json_decode((string)$response->getBody(), true, 512, JSON_THROW_ON_ERROR);
    }
}
