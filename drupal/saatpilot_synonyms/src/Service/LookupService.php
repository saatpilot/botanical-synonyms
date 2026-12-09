<?php

namespace Drupal\saatpilot_synonyms\Service;

use Drupal\Component\Datetime\TimeInterface;
use Drupal\Core\Cache\CacheBackendInterface;
use GuzzleHttp\ClientInterface;
use SaatPilot\BotanicalSynonyms\Formatter;
use SaatPilot\BotanicalSynonyms\HttpFetcher;
use SaatPilot\BotanicalSynonyms\Lookup;

/**
 * Looks up plant names with the saatpilot/botanical-synonyms library.
 *
 * Uses Drupal's HTTP client and cache. Only the plant name is sent to
 * api.catalogueoflife.org and api.gbif.org.
 */
class LookupService {

  /**
   * Cache lifetime for found names (30 days).
   */
  const FOUND_LIFETIME = 2592000;

  /**
   * Cache lifetime for unknown names (3 days).
   */
  const MISS_LIFETIME = 259200;

  /**
   * Constructs a LookupService.
   *
   * @param \GuzzleHttp\ClientInterface $httpClient
   *   The HTTP client.
   * @param \Drupal\Core\Cache\CacheBackendInterface $cache
   *   The cache backend.
   * @param \Drupal\Component\Datetime\TimeInterface $time
   *   The time service.
   */
  public function __construct(
    protected ClientInterface $httpClient,
    protected CacheBackendInterface $cache,
    protected TimeInterface $time,
  ) {}

  /**
   * Looks up a scientific plant name.
   *
   * @param string $name
   *   The scientific name, e.g. "Nepeta cataria".
   *
   * @return array
   *   The lookup record, see \SaatPilot\BotanicalSynonyms\Lookup::lookup().
   *
   * @throws \SaatPilot\BotanicalSynonyms\LookupException
   *   If Catalogue of Life and GBIF cannot be reached.
   */
  public function lookup(string $name): array {
    $query = Lookup::normalizeQueryName($name);
    if ($query === '') {
      return ['found' => FALSE, 'query' => $name];
    }
    $cid = 'saatpilot_synonyms:' . sha1(mb_strtolower($query));
    if ($cached = $this->cache->get($cid)) {
      return $cached->data;
    }
    $record = (new Lookup($this->fetch(...)))->lookup($query);
    $lifetime = !empty($record['found']) ? self::FOUND_LIFETIME : self::MISS_LIFETIME;
    $this->cache->set($cid, $record, $this->time->getRequestTime() + $lifetime);
    return $record;
  }

  /**
   * Renders a record as escaped HTML.
   *
   * @param array $record
   *   The lookup record.
   * @param string $mode
   *   One of "both", "synonyms" or "vernacular".
   * @param string $language
   *   Label language, "en" or "de".
   * @param int $limit
   *   Maximum number of synonyms, 0 for all.
   *
   * @return string
   *   Safe HTML (all values escaped by the library).
   */
  public function renderHtml(array $record, string $mode = 'both', string $language = 'en', int $limit = 0): string {
    $mode = in_array($mode, ['synonyms', 'vernacular', 'both'], TRUE) ? $mode : 'both';
    return Formatter::html($record, $mode, Formatter::normalizeLang($language), max(0, $limit));
  }

  /**
   * Fetches JSON for the library.
   *
   * @param string $url
   *   An API URL.
   *
   * @return mixed
   *   The decoded JSON.
   */
  protected function fetch(string $url): mixed {
    $response = $this->httpClient->request('GET', $url, [
      'headers' => ['Accept' => 'application/json', 'User-Agent' => HttpFetcher::USER_AGENT],
      'timeout' => 15,
    ]);
    return json_decode((string) $response->getBody(), TRUE, 512, JSON_THROW_ON_ERROR);
  }

}
