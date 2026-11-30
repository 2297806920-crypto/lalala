# ChordLab｜写歌实验室 · 啊呆

## Audio V3 · 离线渲染版

本版基于 UI V2，保留新手/专业界面、八小节和弦与旋律、配器和多轨 MIDI 导出。完整播放改为浏览器本地离线渲染。无需 API、服务器音源或外部采样。

## 启动方式

- 独立网页：双击 `index.html`，使用 Chrome / Edge。浏览器如限制 file:// 本地存储，可使用本地 HTTP 服务或 Streamlit。
- Streamlit：在项目目录执行 `python -m pip install -r requirements.txt`，再执行 `python -m streamlit run app.py`。
- 云端：将本 ZIP 目录内容覆盖 GitHub 仓库（注意 `.streamlit/config.toml` 和 `static/index.html`），提交推送并重新部署。Streamlit 读取 `static/index.html`，不是根目录 HTML。

页面外层不再额外显示标题，iframe 尽量占满视口；iframe 内提供独立打开入口。静态 URL 带 HTML 内容哈希，便于识别是否加载新版本。代理路径问题仍可使用 `?absolute_static=1` 或 `CHORDLAB_STATIC_URL` 配置。

## 新播放架构

首次点击播放/修改编曲后：计算编曲事件 → 逐轨 OfflineAudioContext 渲染 → 峰值检测与端点淡化 → 五条同步 AudioBuffer 播放。页面显示实际渲染进度，不使用假倒计时。同一作品再次播放复用缓存。静音、独奏、轨道音量及主音量不需要重新渲染；变更 BPM、和弦、旋律或编配则需要重新渲染。正在播放时的编曲修改可能产生短暂停顿，这是等待新缓存的预期行为。

- 循环边界 18ms 淡入淡出，循环点恰好位于八小节末；尾音不跨越循环。
- 暂停/停止使用各缓冲区的独立淡出，恢复从当前播放位置开始。
- 整段旋律/伴奏试听使用离线缓存；单音、和弦及部分模板预览仍采用短时实时合成。
- 切到不可见页面时暂停，回到页面点击播放恢复；单纯失焦不会再暂停。
- 限制叠加峰值并移除实时 WaveShaper。戴耳机仍先降低系统音量。
- MIDI 导出保留 MIDI Format 1 分轨演奏数据；Logic Pro 中需分配音色。

## 验证

`python verify.py` 验证 JS/Python 语法、部署文件相同及离线渲染标志。Chromium 通过直接注入 HTML 的方式完成默认钢琴及吉他作品离线渲染、五条缓冲播放、暂停继续/缓存复用、变更速度后重新渲染和循环开关测试。浏览器测试环境拦截文件和 HTTP 导航，未完成真实 Streamlit 外壳运行测试、LocalStorage 持久化及真实扬声器听感验证。注入测试环境不支持正常 LocalStorage；正常浏览器部署仍使用既有保存逻辑。
