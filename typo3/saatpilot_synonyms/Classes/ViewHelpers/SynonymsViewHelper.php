<?php

declare(strict_types=1);

namespace SaatPilot\SaatpilotSynonyms\ViewHelpers;

use SaatPilot\BotanicalSynonyms\LookupException;
use SaatPilot\SaatpilotSynonyms\Service\LookupService;
use TYPO3\CMS\Core\Utility\GeneralUtility;
use TYPO3Fluid\Fluid\Core\Rendering\RenderingContextInterface;
use TYPO3Fluid\Fluid\Core\ViewHelper\AbstractViewHelper;

/**
 * Renders synonyms and English common names of a scientific plant name.
 *
 *   <sp:synonyms name="Nepeta cataria" />
 *   <sp:synonyms name="{product.latinName}" mode="synonyms" limit="10" lang="de" />
 */
final class SynonymsViewHelper extends AbstractViewHelper
{
    protected $escapeOutput = false;

    public function initializeArguments(): void
    {
        $this->registerArgument('name', 'string', 'Scientific plant name, e.g. "Nepeta cataria"', true);
        $this->registerArgument('mode', 'string', 'both, synonyms or vernacular', false, 'both');
        $this->registerArgument('lang', 'string', 'Label language: en or de', false, 'en');
        $this->registerArgument('limit', 'int', 'Maximum number of synonyms (0 = all)', false, 0);
    }

    public function render(): string
    {
        return self::renderStatic($this->arguments, fn () => '', $this->renderingContext);
    }

    /**
     * @param array<string, mixed> $arguments
     */
    public static function renderStatic(array $arguments, \Closure $renderChildrenClosure, RenderingContextInterface $renderingContext): string
    {
        $service = GeneralUtility::makeInstance(LookupService::class);
        try {
            $record = $service->lookup((string)$arguments['name']);
        } catch (LookupException) {
            return '';
        }
        return $service->renderHtml($record, (string)$arguments['mode'], (string)$arguments['lang'], (int)$arguments['limit']);
    }
}
