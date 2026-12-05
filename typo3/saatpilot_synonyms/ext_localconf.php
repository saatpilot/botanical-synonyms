<?php

declare(strict_types=1);

use SaatPilot\SaatpilotSynonyms\Controller\LookupController;
use TYPO3\CMS\Core\Cache\Backend\Typo3DatabaseBackend;
use TYPO3\CMS\Core\Cache\Frontend\VariableFrontend;
use TYPO3\CMS\Core\Utility\ExtensionManagementUtility;
use TYPO3\CMS\Extbase\Utility\ExtensionUtility;

defined('TYPO3') or die();

(static function (): void {
    // Classic (non-Composer) installations from TER: use the bundled PHP library when it is not installed via Composer.
    if (!class_exists(\SaatPilot\BotanicalSynonyms\Lookup::class)) {
        $bundled = ExtensionManagementUtility::extPath('saatpilot_synonyms') . 'Resources/Private/PHP/autoload.php';
        if (is_file($bundled)) {
            require_once $bundled;
        }
    }

    ExtensionUtility::configurePlugin(
        'SaatpilotSynonyms',
        'Lookup',
        [LookupController::class => 'form,result'],
        [LookupController::class => 'result'],
        ExtensionUtility::PLUGIN_TYPE_CONTENT_ELEMENT
    );

    $GLOBALS['TYPO3_CONF_VARS']['SYS']['caching']['cacheConfigurations']['saatpilot_synonyms'] ??= [
        'frontend' => VariableFrontend::class,
        'backend' => Typo3DatabaseBackend::class,
        'options' => ['defaultLifetime' => 2592000],
    ];

    // Global Fluid namespace: <sp:synonyms name="Nepeta cataria" /> without a namespace declaration.
    $GLOBALS['TYPO3_CONF_VARS']['SYS']['fluid']['namespaces']['sp'][] = 'SaatPilot\\SaatpilotSynonyms\\ViewHelpers';
})();
