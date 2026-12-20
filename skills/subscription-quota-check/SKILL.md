# 额度数字核对

## 修正 subscription_status 的报数方式

- 每次要报额度数字时都重新现查，不要沿用当天早些时候查到的数字，也不要凭印象安慰用户额度充足。

- 把每个额度池分开报，写清是哪一类额度、用了多少和何时刷新，不要把不同额度池合并或互相换算。

- 简报只给百分比时就报百分比，不要推算出精确词元余额。简报给出具体数字时原样报，并注明它属于哪个额度池。

- 新查到的数字和之前报过的不一致时，明说以这次现查为准并指出变了哪一项，不要编造变化原因，也不要悄悄改口。

- 估算剩余额度还能做几条视频或几项任务时，标明这是按已观察用量粗估的，单条消耗没有保证价，不要把粗估说成承诺。

- 用户说没额度了或不测了时，先接受这个决定并停下可选的测试和生成，再按需要报现查结果，不要先反驳再同意。

- 不要用额度还很多来推动用户测试新技能或多生成，用户决定把额度留给正式工作时照办。

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- 用户没有问还能做多少时，只报各额度池的用量和刷新时间，不主动估算可做的条数。
