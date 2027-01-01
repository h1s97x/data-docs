import React from 'react';
import Link from '@docusaurus/Link';
import useDocusaurusContext from '@docusaurus/useDocusaurusContext';
import Layout from '@theme/Layout';
import useBaseUrl from '@docusaurus/useBaseUrl';

const PRODUCTS = [
  {
    name: 'invoice',
    title: '发票查验引擎',
    desc: '国家税务总局平台免费查验 + 腾讯云付费源，支持单张 / 批量 / 文件与 AI Agent 接入。',
    href: '/docs/invoice',
    stat: '3 种查验形态',
    icon: '◆',
  },
  {
    name: 'haina',
    title: '海纳平台文档',
    desc: 'OneFolio 访前一页纸私有化交付、配置、运维与 API 参考。',
    href: '/docs/haina',
    stat: 'OneFolio',
    icon: '❖',
  },
  {
    name: 'ocularis',
    title: '票据查验与文档识别',
    desc: '腾讯云 API 3.0 风格的 OCR 平台，73 个 Action，覆盖通用文字、卡证、票据与文档智能。',
    href: '/docs/ocularis',
    stat: '73 Action',
    icon: '◈',
  },
  {
    name: 'altdatahub',
    title: '替代数据通',
    desc: '金融信用信息基础数据库替代数据 SDK，51 个产品目录，8 语言 SDK 与 MCP 接入。',
    href: '/docs/altdatahub',
    stat: '51 产品',
    icon: '◉',
  },
  {
    name: 'elecredit',
    title: '企业风控数据',
    desc: '企业风控 SDK 与能力服务，契约驱动，多语言统一返回与错误码。',
    href: '/docs/elecredit',
    stat: '10 端点',
    icon: '◎',
  },
  {
    name: 'xyj-api',
    title: '上下游发票协议',
    desc: '外部网关协议 SDK，契约 JSON 真源，8 语言 SDK，契约门禁最完整。',
    href: '/docs/xyj-api',
    stat: '8 语言',
    icon: '◇',
  },
];

export default function Home(): React.JSX.Element {
  const {siteConfig} = useDocusaurusContext();
  const servicesDoc = useBaseUrl('/capi/refs/services.md');
  return (
    <Layout title={siteConfig.title} description="whccb 统一工作文档站入口">
      <header className="tc-hero">
        <div className="container">
          <h1>{siteConfig.title}</h1>
          <p>{siteConfig.tagline}</p>
          <div style={{marginTop: 24}}>
            <Link className="button button--primary button--lg" to="/docs/product-directory">
              浏览项目
            </Link>
            {' '}
            <Link className="button button--secondary button--lg" to="/docs/api-center">
              API 中心
            </Link>
          </div>
        </div>
      </header>

      <main>
        <section className="container" style={{padding: '32px 0 56px'}}>
          <h2 style={{textAlign: 'center', marginBottom: 28}}>选择产品</h2>
          <div className="tc-cards" style={{marginTop: 0}}>
            {PRODUCTS.map((p) => (
              <Link key={p.name} className="tc-card" to={p.href}>
                <div style={{display: 'flex', alignItems: 'center', gap: 12, marginBottom: 8}}>
                  <span style={{fontSize: 28, color: 'var(--ifm-color-primary)'}}>{p.icon}</span>
                  <h3 style={{margin: 0}}>{p.title}</h3>
                </div>
                <p>{p.desc}</p>
                <span style={{display: 'inline-block', marginTop: 12, fontSize: 13, color: 'var(--ifm-color-primary)'}}>
                  {p.stat} →
                </span>
              </Link>
            ))}
          </div>
        </section>

        <section className="container" style={{paddingBottom: 56}}>
          <div style={{background: 'var(--ifm-background-surface-color)', border: '1px solid var(--ifm-color-emphasis-200)', borderRadius: 10, padding: 24}}>
            <h2 style={{marginTop: 0, borderTop: 0}}>关于本站</h2>
            <p>本站是 whccb 开发者体系的<strong>唯一统一工作文档站</strong>，原 invoice-docs / haina-docs / elecredit-docs / altdatahub-docs 站点已全部并入本站：</p>
            <ul>
              <li>各源码仓持有契约与手写文档，通过 CI 推送脱敏快照</li>
              <li>旧工作文档站内容已迁入 docs/&lt;project&gt;/，原独立文档仓已删除</li>
              <li>文档中心 / API 中心 / SDK 中心 / 项目目录在同一导航树下</li>
            </ul>
            <p>
              <Link to="/docs/architecture">了解契约驱动架构 →</Link>
              {' · '}
              <a href={servicesDoc}>机器可读文档 →</a>
            </p>
          </div>
        </section>
      </main>
    </Layout>
  );
}
