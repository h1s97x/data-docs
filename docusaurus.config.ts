import type {Config} from '@docusaurus/types';
import type * as Preset from '@docusaurus/preset-classic';
import {themes as prismThemes} from 'prism-react-renderer';

const baseUrl = process.env.DOCS_BASE_URL || '/data-docs/';

const config: Config = {
  title: 'whccb 统一工作文档站',
  tagline: '项目目录 · API 中心 · SDK 中心 · 六项目接入指南',
  favicon: 'img/favicon.ico',
  url: 'https://h1s97x.github.io',
  baseUrl,
  organizationName: 'h1s97x',
  projectName: 'data-docs',
  onBrokenLinks: 'warn',
  onBrokenMarkdownLinks: 'warn',
  i18n: {defaultLocale: 'zh-CN', locales: ['zh-CN']},
  presets: [
    [
      'classic',
      {
        docs: {
          path: 'docs',
          routeBasePath: 'docs',
          sidebarPath: './sidebars.ts',
          editUrl: process.env.DOCS_EDIT_LINK || undefined,
          showLastUpdateTime: true,
          numberPrefixParser: false,
        },
        blog: false,
        theme: {customCss: './src/css/custom.css'},
      } satisfies Preset.Options,
    ],
  ],
  themeConfig: {
    image: 'img/og.png',
    navbar: {
      title: 'whccb 工作文档站',
      logo: {alt: 'whccb', src: 'img/logo.svg'},
      items: [
        {to: '/', label: '文档中心', position: 'left'},
        {to: '/docs/product-directory', label: '项目目录', position: 'left'},
        {to: '/docs/api-center', label: 'API 中心', position: 'left'},
        {to: '/docs/sdk-center', label: 'SDK 中心', position: 'left'},
        {
          label: '产品文档',
          position: 'left',
          items: [
            {to: '/docs/invoice', label: 'invoice · 发票查验引擎'},
            {to: '/docs/haina', label: 'haina · 海纳平台文档'},
            {to: '/docs/ocularis', label: 'ocularis · 票据查验与 OCR'},
            {to: '/docs/altdatahub', label: 'altdatahub · 替代数据通'},
            {to: '/docs/elecredit', label: 'elecredit · 企业风控'},
            {to: '/docs/xyj-api', label: 'xyj-api · 上下游发票'},
          ],
        },
        {type: 'search', position: 'right'},
        {href: 'https://cnb.cool/h1s97x/whccb/ocularis/-/blob/main/STANDARD.md', label: '规范', position: 'right'},
      ],
    },
    footer: {
      style: 'dark',
      links: [
        {title: '文档', items: [
          {label: '项目目录', to: '/docs/product-directory'},
          {label: 'API 中心', to: '/docs/api-center'},
          {label: 'SDK 中心', to: '/docs/sdk-center'},
        ]},
        {title: '资源', items: [
          {label: '机器可读文档', href: `pathname://${baseUrl}capi/refs/services.md`},
          {label: '平台规范', href: 'https://cnb.cool/h1s97x/whccb/ocularis/-/blob/main/STANDARD.md'},
        ]},
      ],
      copyright: `© ${new Date().getFullYear()} h1s97x · whccb 统一工作文档站`,
    },
    prism: {theme: prismThemes.github, darkTheme: prismThemes.dracula},
    algolia: undefined,
  } satisfies Preset.ThemeConfig,
  plugins: [],
};

export default config;
