import React from 'react';
import Link from '@docusaurus/Link';
import useDocusaurusContext from '@docusaurus/useDocusaurusContext';
import OriginalNavbar from '@theme-original/Navbar';

export default function Navbar(): React.JSX.Element {
  const {siteConfig} = useDocusaurusContext();
  return (
    <>
      {/* 深色全局条：对标腾讯云顶部产品导航 */}
      <div className="tc-global-bar">
        <div className="container tc-global-inner">
          <div className="tc-global-links">
            <a href="https://cloud.tencent.com/" target="_blank" rel="noreferrer">产品</a>
            <a href="https://cloud.tencent.com/solution" target="_blank" rel="noreferrer">解决方案</a>
            <a href="https://cloud.tencent.com/product" target="_blank" rel="noreferrer">定价</a>
            <Link to="/docs/product-directory">开发者</Link>
          </div>
          <div className="tc-global-right">
            <Link to="/docs/intro">{siteConfig.title}</Link>
          </div>
        </div>
      </div>
      {/* 原 Docusaurus 导航条作为白色频道条 */}
      <div className="tc-channel-bar">
        <OriginalNavbar />
      </div>
    </>
  );
}
