<?php

declare(strict_types=1);

use TYPO3\CMS\Core\Utility\ExtensionManagementUtility;
use TYPO3\CMS\Extbase\Utility\ExtensionUtility;

defined('TYPO3') or die();

(static function (): void {
    $signature = ExtensionUtility::registerPlugin(
        'SaatpilotSynonyms',
        'Lookup',
        'LLL:EXT:saatpilot_synonyms/Resources/Private/Language/locallang.xlf:plugin.title',
        'ext-saatpilot-synonyms',
        'plugins',
        'LLL:EXT:saatpilot_synonyms/Resources/Private/Language/locallang.xlf:plugin.description'
    );
    ExtensionManagementUtility::addToAllTCAtypes(
        'tt_content',
        '--div--;LLL:EXT:core/Resources/Private/Language/Form/locallang_tabs.xlf:plugin,pi_flexform',
        $signature,
        'after:subheader'
    );
    $GLOBALS['TCA']['tt_content']['types'][$signature]['columnsOverrides']['pi_flexform']['config']['ds']
        = 'FILE:EXT:saatpilot_synonyms/Configuration/FlexForms/Lookup.xml';
})();
