import type {SidebarsConfig} from '@docusaurus/plugin-content-docs';

const sidebars: SidebarsConfig = {
  docs: [
    {
      type: 'category',
      label: 'Introducción',
      collapsed: false,
      items: [
        'intro/que-es',
        'intro/instalacion',
      ],
    },
    {
      type: 'category',
      label: 'Módulos',
      collapsed: false,
      items: [
        'modulos/senales',
        'modulos/medias-moviles',
        'modulos/safeguard',
        'modulos/soporte-resistencia',
        'modulos/fibonacci',
        'modulos/tabla-status',
        'modulos/bar-color',
      ],
    },
    {
      type: 'category',
      label: 'Código Pine Script',
      collapsed: false,
      items: [
        'codigo/pine-script',
      ],
    },
    {
      type: 'category',
      label: 'Fórmula (Investigación)',
      collapsed: true,
      items: [
        'formula/hipotesis-a',
        'formula/hipotesis-b',
        'formula/hipotesis-c',
      ],
    },
  ],
};

export default sidebars;
