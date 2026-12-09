import React from 'react';
import OriginalContent from '@theme-original/DocItem/Content';
import type ContentType from '@theme/DocItem/Content';
import type {WrapperProps} from '@docusaurus/types';

type Props = WrapperProps<typeof ContentType>;

/** 在每篇文档正文前注入腾讯云式文章工具条。 */
export default function ContentWrapper(props: Props): React.JSX.Element {
  const metadata = (props as any)?.metadata;
  const updated = metadata?.updatedAt ? new Date(metadata.updatedAt).toLocaleDateString('zh-CN') : '';
  const shareUrl = typeof window !== 'undefined' ? window.location.href : '';

  return (
    <>
      <div className="tc-article-tools">
        {updated && <span className="tc-article-meta">最近更新：{updated}</span>}
        <span className="tc-article-actions">
          <a
            href={`https://service.weibo.com/share/share.php?url=${encodeURIComponent(shareUrl)}`}
            target="_blank"
            rel="noreferrer"
          >微博</a>
          <button
            type="button"
            onClick={() => navigator.clipboard?.writeText(shareUrl)}
          >复制链接</button>
          <a href="/capi/refs/services.md">下载文档</a>
        </span>
      </div>
      <OriginalContent {...props} />
    </>
  );
}
