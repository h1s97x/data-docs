import React from 'react';
import Link from '@docusaurus/Link';

export type ApiRow = {
  action: string;
  summary: string;
  implemented: boolean;
  frequency: number;
  flags?: string[];
};

type Props = {rows: ApiRow[]};

/** API 概览表：Action / 接口功能 / 状态 / 频控。 */
export default function ApiOverviewTable({rows}: Props): React.JSX.Element {
  return (
    <table>
      <thead>
        <tr>
          <th>接口名称</th>
          <th>接口功能</th>
          <th>状态</th>
          <th>频率限制（次/秒）</th>
        </tr>
      </thead>
      <tbody>
        {rows.map((r) => (
          <tr key={r.action}>
            <td><Link to={`/docs/ocularis/api/${r.action}`}>{r.action}</Link></td>
            <td>{r.summary}</td>
            <td>{r.implemented ? '已实现' : '未开通'}</td>
            <td>{r.frequency}</td>
          </tr>
        ))}
      </tbody>
    </table>
  );
}
