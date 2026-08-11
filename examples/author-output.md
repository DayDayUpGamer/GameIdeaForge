# Author-mode Output Example

## IdeaCollection

- `IdeaId`: `IDEA-001`
- `IdeaName`: ⚠ 待补充

## 设计状态

- **方案类型**：AI Design Proposal
- **用户已确认约束**：手机平台、竖屏、轻量 RTS、参考《红色警戒》的基地建设/兵种克制方向、单机 PVE MVP
- **AI完成设计范围**：核心规则、操作、胜负、成长、美术方向、社交范围、玩法预览
- **尚未验证**：市场表现、买量效率、留存等外部研究结论

| 字段 | 内容 |
|---|---|
| 创意提供者 | ⚠ 待补充 |
| 参考游戏 | 用户参考《红色警戒》：基地建设、资源管理、兵种克制。具体轻量化结构由本方案重新设计。 |
| 游戏一句话概述 | 在竖屏三路线战场上建设关键设施、生产克制兵种并分配到不同战线，逐步突破敌方基地的轻量 RTS。 |
| 游戏所属类型 | 竖屏手机 RTS / 单机 PVE / 轻量基地战 |
| 游戏乐趣点 | 快速识别敌方兵种并反制；三条路线之间做资源取舍；部队推进、占点和摧毁建筑形成强即时反馈。 |
| 核心规则/机制 | 己方基地位于底部、敌方基地位于顶部，中间三条固定路线。单一资源持续产出；建筑决定可用单位/支援能力；单位部署后自动行军和战斗，玩家负责建设、兵种选择、路线分配与关键技能时机。 |
| 操作方式 | 点击建造建筑；点击兵种卡后点击/拖向目标路线部署；点击支援技能后选择目标区域。取消传统 RTS 框选、多单位微操和自由寻路。 |
| 胜负条件 | 摧毁敌方总部获胜；己方总部被摧毁失败。MVP 关卡通过不同敌方波次与路线压力制造挑战。 |
| 成长系统 | 局内：通过兵营、战车工厂、指挥中心逐步解锁步兵、坦克、火箭兵和支援能力。局外：MVP 采用关卡推进 + 新单位解锁，不加入复杂数值养成；后续可扩展指挥官专精和科技树。 |
| 可市场化的主题（美术） | 近未来桌面战争 / 玩具军团：高辨识度红蓝阵营、模块化基地、夸张单位轮廓和清晰路线表现。**市场验证状态：⚠ 尚未进行外部市场验证。** |
| 社交功能/愿景 | MVP 不包含实时社交/PVP，优先验证核心战斗。后续可扩展异步排行榜、好友挑战；公会/实时多人不进入首版范围。 |
| 玩法预览 | 开局建造基础兵营并向左路部署步兵；占领资源点后收入提升。右路出现敌方坦克预警，玩家暂停升级经济并部署火箭兵反制；守住右路后重新把资源投入战车工厂，组织坦克从中路推进，逐步压向敌方总部。视觉资产可在 Auto Visual Gate 通过后生成。 |

### Gap Resolution examples

- `创意提供者` -> `USER_INPUT_REQUIRED` -> `⚠ 待补充`
- `成长系统` -> `DESIGNABLE_GAP` -> 已由 Author 完成
- `art_theme` -> `DESIGNABLE_GAP` -> 已由 Author 完成
- `市场表现是否更好` -> `RESEARCH_REQUIRED` -> 尚未验证
- `实时社交` -> `OPTIONAL_OR_NA` -> MVP 明确不做

No repeated per-row AI-suggestion prefix is needed because the proposal-level provenance already identifies the AI-authored scope.


> If the user later says “采用这版方案作为当前设计”, the authored proposal becomes `CONFIRMED_AI_PROPOSAL`; later AI optimization changes are tracked separately as `ADOPTED_AI_CHANGE`.
