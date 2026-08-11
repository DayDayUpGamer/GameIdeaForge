# Visualize Example Input

User request:

```text
把下面创意按标准格式整理，然后给“玩法预览”生成一张战斗玩法示意图，
再给“可市场化的主题（美术）”生成两个差异明显的方向。

创意：参考红警做简化版，竖屏手机平台。底部是我方基地，顶部是敌方基地，
中间三条路线。玩家造兵并选择路线派出，单位自动战斗。
```

Expected operation intent:

```text
Normalize + Suggest + Visualize
NeedGameplayPreviewImage = true
NeedArtThemeImage = true
Adopt = false unless separately authorized
Reason: the user asked the AI to invent two different art directions
```
