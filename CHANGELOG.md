# ChordLab 修复记录

## 2026-11-30

### 交互逻辑
- 时间轴小节尺点击此前被 `button` 通用过滤条件提前拦截；已将小节尺分支移动到过滤之前。
- 增加尺标按钮的 Enter / Space 键盘选择支持。

### 音频
- 试听音源此前直接停止，快速切换和弦/音符时可能产生点击瞬态；增加独立试听总线并使用短淡出。
- 试听切换统一创建新的 source set，并取消旧试听定时器，避免旧定时器误停新试听。
- 降低默认主音量、试听增益和最终 Trim，进一步增加总线余量。
- AudioContext 被 suspend / interrupted 时暂停 Transport 并保留小节位置；已 closed 时允许重建。
- 音频淡出在 AudioContext 非 running 时直接静音和停止音源，避免 AudioContext 时间冻结时墙钟定时器提前把总线恢复到 unity。
- 页面 blur / visibilitychange 时暂停播放并保存，返回后由用户点击播放恢复。

### 部署 / 使用
- Streamlit 页面增加「独立标签页打开」入口，绕开宿主工作区/iframe 生命周期带来的部分音频限制。
- 增加「启用声音」按钮，明确处理浏览器音频权限和用户手势要求。

## 自动化检查结果
- Chromium：时间轴鼠标/键盘选择、快捷和弦插入与自动前进、批量和弦输入、播放/停止、页面隐藏后恢复、AudioContext suspend 后恢复、closed 后重建均通过。
- Web Audio Analyser 在默认演示 2 秒窗口内测得峰值约 0.13–0.20（受采样窗口和浏览器实现影响；不代表声压级）。
- 390px 视口页面无横向溢出。
- Node.js `--check` 通过；Python `py_compile` 通过。
- 未在真实 iOS/Android 设备、Safari、Streamlit Cloud 实际部署环境和 Logic Pro 内做端到端验证。

## 2026-11-30 — Audio preload and scheduler update

- Added a visible pre-play preparation countdown (about 1.4 seconds on first play).
- Pre-generated and cached guitar buffers used by the current arrangement in small batches.
- Replaced whole-song node creation at playback start with a 3.2-second rolling look-ahead queue, refreshed every 80 ms.
- Reduced output headroom and Waveshaper oversampling cost; softened several transient attacks.
- Internal BPM/loop/edit resynchronization uses a short warm-up instead of the full first-play delay.
- Clear pending scheduled events on stop, pause, and natural end.

## UI v2 — New layout
- Beginner view uses eight editable chord cards and a central quick-chord palette; professional mode restores the full timeline and mixer.
- Compact navigation, collapsible batch input and tools, responsive layout, persistent mode choice when browser storage is available.
- Audio synthesis and rolling scheduler unchanged.
- Chromium content-rendering checks passed for mode switch, chord selection, insertion, batch input, recommendation, transport indicators and mobile width. Actual deployment and listening not verified.
