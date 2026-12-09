<?php

namespace Drupal\saatpilot_synonyms\Plugin\Block;

use Drupal\Core\Block\Attribute\Block;
use Drupal\Core\Block\BlockBase;
use Drupal\Core\Form\FormBuilderInterface;
use Drupal\Core\Form\FormStateInterface;
use Drupal\Core\Language\LanguageManagerInterface;
use Drupal\Core\Plugin\ContainerFactoryPluginInterface;
use Drupal\Core\StringTranslation\TranslatableMarkup;
use Drupal\saatpilot_synonyms\Form\LookupForm;
use Drupal\saatpilot_synonyms\Service\LookupService;
use SaatPilot\BotanicalSynonyms\Formatter;
use SaatPilot\BotanicalSynonyms\LookupException;
use Symfony\Component\DependencyInjection\ContainerInterface;

/**
 * Provides the "Botanical synonyms lookup" block.
 */
#[Block(
  id: 'saatpilot_synonyms_lookup',
  admin_label: new TranslatableMarkup('Botanical synonyms lookup (SaatPilot)'),
  category: new TranslatableMarkup('SaatPilot'),
)]
class SynonymsLookupBlock extends BlockBase implements ContainerFactoryPluginInterface {

  /**
   * Constructs the block.
   *
   * @param array $configuration
   *   Plugin configuration.
   * @param string $plugin_id
   *   Plugin ID.
   * @param mixed $plugin_definition
   *   Plugin definition.
   * @param \Drupal\saatpilot_synonyms\Service\LookupService $lookup
   *   The lookup service.
   * @param \Drupal\Core\Form\FormBuilderInterface $formBuilder
   *   The form builder.
   * @param \Drupal\Core\Language\LanguageManagerInterface $languageManager
   *   The language manager.
   */
  public function __construct(
    array $configuration,
    $plugin_id,
    $plugin_definition,
    protected LookupService $lookup,
    protected FormBuilderInterface $formBuilder,
    protected LanguageManagerInterface $languageManager,
  ) {
    parent::__construct($configuration, $plugin_id, $plugin_definition);
  }

  /**
   * {@inheritdoc}
   */
  public static function create(ContainerInterface $container, array $configuration, $plugin_id, $plugin_definition) {
    return new static(
      $configuration,
      $plugin_id,
      $plugin_definition,
      $container->get('saatpilot_synonyms.lookup'),
      $container->get('form_builder'),
      $container->get('language_manager'),
    );
  }

  /**
   * {@inheritdoc}
   */
  public function defaultConfiguration() {
    return [
      'mode' => 'both',
      'language' => 'auto',
      'limit' => 0,
      'name' => '',
    ];
  }

  /**
   * {@inheritdoc}
   */
  public function blockForm($form, FormStateInterface $form_state) {
    $form['name'] = [
      '#type' => 'textfield',
      '#title' => $this->t('Fixed plant name (optional)'),
      '#description' => $this->t('If set, the block shows this plant name directly instead of a search form.'),
      '#default_value' => $this->configuration['name'],
      '#maxlength' => 180,
    ];
    $form['mode'] = [
      '#type' => 'select',
      '#title' => $this->t('What to show'),
      '#options' => [
        'both' => $this->t('Synonyms and English common names'),
        'synonyms' => $this->t('Synonyms only'),
        'vernacular' => $this->t('English common names only'),
      ],
      '#default_value' => $this->configuration['mode'],
    ];
    $form['language'] = [
      '#type' => 'select',
      '#title' => $this->t('Language of the result labels'),
      '#options' => [
        'auto' => $this->t('Automatic (interface language)'),
        'en' => $this->t('English'),
        'de' => $this->t('German'),
        'fr' => $this->t('French'),
        'es' => $this->t('Spanish'),
        'it' => $this->t('Italian'),
        'nl' => $this->t('Dutch'),
      ],
      '#default_value' => $this->configuration['language'],
    ];
    $form['limit'] = [
      '#type' => 'number',
      '#title' => $this->t('Maximum number of synonyms'),
      '#description' => $this->t('0 shows all synonyms.'),
      '#min' => 0,
      '#max' => 500,
      '#default_value' => $this->configuration['limit'],
    ];
    return $form;
  }

  /**
   * {@inheritdoc}
   */
  public function blockSubmit($form, FormStateInterface $form_state) {
    $this->configuration['name'] = trim((string) $form_state->getValue('name'));
    $this->configuration['mode'] = $form_state->getValue('mode');
    $this->configuration['language'] = $form_state->getValue('language');
    $this->configuration['limit'] = (int) $form_state->getValue('limit');
  }

  /**
   * {@inheritdoc}
   */
  public function build() {
    $language = $this->configuration['language'];
    if ($language === 'auto') {
      $language = Formatter::normalizeLang($this->languageManager->getCurrentLanguage()->getId());
    }
    $name = $this->configuration['name'];
    if ($name !== '') {
      try {
        $record = $this->lookup->lookup($name);
      }
      catch (LookupException $exception) {
        return [];
      }
      return [
        '#type' => 'inline_template',
        '#template' => '{{ html|raw }}',
        '#context' => [
          'html' => $this->lookup->renderHtml($record, $this->configuration['mode'], $language, (int) $this->configuration['limit']),
        ],
        '#attached' => ['library' => ['saatpilot_synonyms/lookup']],
        '#cache' => ['max-age' => 86400],
      ];
    }
    return $this->formBuilder->getForm(LookupForm::class, [
      'mode' => $this->configuration['mode'],
      'language' => $this->configuration['language'],
      'limit' => (int) $this->configuration['limit'],
    ]);
  }

}
