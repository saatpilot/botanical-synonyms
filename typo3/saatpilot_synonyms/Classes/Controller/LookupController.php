<?php

declare(strict_types=1);

namespace SaatPilot\SaatpilotSynonyms\Controller;

use Psr\Http\Message\ResponseInterface;
use SaatPilot\BotanicalSynonyms\LookupException;
use SaatPilot\SaatpilotSynonyms\Service\LookupService;
use TYPO3\CMS\Core\Site\Entity\SiteLanguage;
use TYPO3\CMS\Frontend\ContentObject\ContentObjectRenderer;
use TYPO3\CMS\Extbase\Mvc\Controller\ActionController;

final class LookupController extends ActionController
{
    public function __construct(private readonly LookupService $lookupService)
    {
    }

    public function formAction(): ResponseInterface
    {
        $fixed = trim((string)($this->settings['name'] ?? ''));
        if ($fixed !== '') {
            return $this->renderResult($fixed, false);
        }
        $this->assignContentData();
        return $this->htmlResponse();
    }

    public function resultAction(string $name = ''): ResponseInterface
    {
        return $this->renderResult(trim($name), true);
    }

    private function renderResult(string $name, bool $showAgain): ResponseInterface
    {
        $this->view->assign('name', $name);
        $this->view->assign('showAgain', $showAgain);
        $this->assignContentData();
        if (mb_strlen($name) < 5) {
            $this->view->assign('emptyInput', true);
            return $this->htmlResponse($this->view->render('Form'));
        }
        try {
            $record = $this->lookupService->lookup($name);
            $html = $this->lookupService->renderHtml(
                $record,
                (string)($this->settings['mode'] ?? 'both'),
                $this->resolveLanguage(),
                (int)($this->settings['limit'] ?? 0)
            );
            $this->view->assign('resultHtml', $html);
        } catch (LookupException) {
            $this->view->assign('error', true);
        }
        return $this->htmlResponse($this->view->render('Result'));
    }

    private function assignContentData(): void
    {
        $contentObject = $this->request->getAttribute('currentContentObject');
        $this->view->assign('data', $contentObject instanceof ContentObjectRenderer ? $contentObject->data : []);
    }

    private function resolveLanguage(): string
    {
        $setting = (string)($this->settings['language'] ?? 'auto');
        if ($setting !== '' && $setting !== 'auto') {
            return \SaatPilot\BotanicalSynonyms\Formatter::normalizeLang($setting);
        }
        $language = $this->request->getAttribute('language');
        $code = $language instanceof SiteLanguage ? $language->getLocale()->getLanguageCode() : 'en';
        return \SaatPilot\BotanicalSynonyms\Formatter::normalizeLang($code);
    }
}
