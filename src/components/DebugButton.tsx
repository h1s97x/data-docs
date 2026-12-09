import React from 'react';

type Props = {
  action: string;
  testerUrl?: string;
};

/** 点击调试：链接到 API Tester 并预填 Action。不写死凭据或内网地址。 */
export default function DebugButton({action, testerUrl = 'http://127.0.0.1:8088/'}: Props) {
  const url = `${testerUrl.replace(/\/$/, '')}/?action=${encodeURIComponent(action)}`;
  return (
    <a className="debug-button" href={url} target="_blank" rel="noreferrer">
      点击调试
    </a>
  );
}
