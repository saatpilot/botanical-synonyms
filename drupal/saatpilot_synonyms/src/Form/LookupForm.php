<?php

namespace Drupal\saatpilot_synonyms\Form;

use Drupal\Core\Form\FormBase;
use Drupal\Core\Form\FormStateInterface;
use Drupal\Core\Language\LanguageManagerInterface;
use Drupal\saatpilot_synonyms\Service\LookupService;
use Symfony\Component\DependencyInjection\ContainerInterface;
use SaatPilot\BotanicalSynonyms\Formatter;
use SaatPilot\BotanicalSynonyms\LookupException;

/**
 * Search form for the botanical synonyms block.
 */
class LookupForm extends FormBase {

  /**
   * Constructs a LookupForm.
   *
   * @param \Drupal\saatpilot_synonyms\Service\LookupService $lookup
   *   The lookup service.
   * @param \Drupal\Core\Language\LanguageManagerInterface $languageManager
   *   The language manager.
   */
  public function __construct(
    protected LookupService $lookup,
    protected LanguageManagerInterface $languageManager,
  ) {}

  /**
   * {@inheritdoc}
   */
  public static function create(ContainerInterface $container) {
    return new static(
      $container->get('saatpilot_synonyms.lookup'),
      $container->get('language_manager'),
    );
  }

  /**
   * {@inheritdoc}
   */
  public function getFormId() {
    return 'saatpilot_synonyms_lookup_form';
  }

  /**
   * {@inheritdoc}
   *
   * @param array $form
   *   The form.
   * @param \Drupal\Core\Form\FormStateInterface $form_state
   *   The form state.
   * @param array $settings
   *   Block settings: mode, language, limit.
   */
  public function buildForm(array $form, FormStateInterface $form_state, array $settings = []) {
    $form_state->set('saatpilot_settings', $settings);
    $form['#attached']['library'][] = 'saatpilot_synonyms/lookup';
    $form['name'] = [
      '#type' => 'textfield',
      '#title' => $this->t('Scientific plant name'),
      '#placeholder' => $this->t('e.g. Nepeta cataria'),
      '#maxlength' => 180,
      '#required' => TRUE,
    ];
    $form['actions'] = ['#type' => 'actions'];
    $form['actions']['submit'] = [
      '#type' => 'submit',
      '#value' => $this->t('Look up'),
    ];
    if ($result = $form_state->get('saatpilot_result')) {
      $form['result'] = [
        '#type' => 'inline_template',
        '#template' => '{{ html|raw }}',
        '#context' => ['html' => $result],
        '#weight' => 10,
      ];
    }
    return $form;
  }

  /**
   * {@inheritdoc}
   */
  public function validateForm(array &$form, FormStateInterface $form_state) {
    if (mb_strlen(trim((string) $form_state->getValue('name'))) < 5) {
      $form_state->setErrorByName('name', $this->t('Please enter a scientific plant name with at least 5 characters.'));
    }
  }

  /**
   * {@inheritdoc}
   */
  public function submitForm(array &$form, FormStateInterface $form_state) {
    $settings = $form_state->get('saatpilot_settings') ?: [];
    $language = $settings['language'] ?? 'auto';
    if ($language === 'auto') {
      $language = Formatter::normalizeLang($this->languageManager->getCurrentLanguage()->getId());
    }
    try {
      $record = $this->lookup->lookup(trim((string) $form_state->getValue('name')));
      $html = $this->lookup->renderHtml($record, $settings['mode'] ?? 'both', $language, (int) ($settings['limit'] ?? 0));
      $form_state->set('saatpilot_result', $html);
    }
    catch (LookupException $exception) {
      $this->messenger()->addError($this->t('The lookup failed because Catalogue of Life and GBIF could not be reached. Please try again later.'));
    }
    $form_state->setRebuild();
  }

}
