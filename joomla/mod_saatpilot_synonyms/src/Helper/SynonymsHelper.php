<?php

/**
 * @package     SaatPilot.Site
 * @subpackage  mod_saatpilot_synonyms
 *
 * @copyright   (C) 2026 SaatPilot (Steffen Bauer), https://www.saatpilot.de
 * @license     GNU General Public License version 2 or later; see LICENSE.txt
 */

namespace SaatPilot\Module\BotanicalSynonyms\Site\Helper;

use Joomla\CMS\Cache\CacheControllerFactoryInterface;
use Joomla\CMS\Factory;
use Joomla\CMS\Http\HttpFactory;
use SaatPilot\BotanicalSynonyms\Formatter;
use SaatPilot\BotanicalSynonyms\HttpFetcher;
use SaatPilot\BotanicalSynonyms\Lookup;
use SaatPilot\BotanicalSynonyms\LookupException;

\defined('_JEXEC') or die;

require_once \dirname(__DIR__, 2) . '/lib/autoload.php';

/**
 * Helper that looks up a plant name and renders the result (cached for 30 days).
 */
final class SynonymsHelper
{
    /**
     * @param   string  $name      Scientific plant name
     * @param   string  $mode      both|synonyms|vernacular
     * @param   string  $language  en|de|fr|es|it|nl
     * @param   int     $limit     Maximum number of synonyms, 0 = all
     *
     * @return  string  Escaped HTML
     *
     * @throws  LookupException
     */
    public static function render(string $name, string $mode, string $language, int $limit): string
    {
        $query = Lookup::normalizeQueryName($name);
        if ($query === '') {
            $record = ['found' => false, 'query' => $name];
        } else {
            $cache = Factory::getContainer()->get(CacheControllerFactoryInterface::class)->createCacheController('callback', [
                'defaultgroup' => 'mod_saatpilot_synonyms',
                'caching' => true,
                'lifetime' => 43200,
            ]);
            $record = $cache->get([self::class, 'lookup'], [$query], 'taxon_' . sha1(mb_strtolower($query)));
        }
        $mode = \in_array($mode, ['synonyms', 'vernacular', 'both'], true) ? $mode : 'both';
        return Formatter::html($record, $mode, Formatter::normalizeLang($language), max(0, $limit));
    }

    /**
     * Performs the live lookup (called through the cache controller).
     *
     * @param   string  $query  Normalised plant name
     *
     * @return  array
     *
     * @throws  LookupException
     */
    public static function lookup(string $query): array
    {
        $http = HttpFactory::getHttp();
        $fetch = static function (string $url) use ($http) {
            $response = $http->get($url, ['Accept' => 'application/json', 'User-Agent' => HttpFetcher::USER_AGENT], 15);
            if ($response->code < 200 || $response->code >= 300) {
                throw new \RuntimeException('HTTP ' . $response->code);
            }
            return json_decode((string) $response->body, true, 512, JSON_THROW_ON_ERROR);
        };
        return (new Lookup($fetch))->lookup($query);
    }
}
