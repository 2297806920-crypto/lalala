# ChordLab｜写歌实验室

> 八小节写歌、和声教学、真实 Web Audio 试听与标准 MIDI 导出的交互式 DAW 教学页面。  
> Designed by 啊呆。

## 三步部署到 Streamlit Community Cloud

### 1. 推送到 GitHub

保持以下仓库结构，不要把 `static/index.html` 改名或移到根目录：

```text
app.py
requirements.txt
.streamlit/config.toml
static/index.html
README.md
```

首次推送：

```bash
git init
git add app.py requirements.txt .streamlit/config.toml static/index.html README.md
git commit -m "deploy ChordLab"
git branch -M main
git remote add origin https://github.com/<your-account>/<your-repo>.git
git push -u origin main
```

### 2. 在 Streamlit Community Cloud 创建应用

打开 <https://share.streamlit.io/> → **New app** → 选择仓库与 `main` 分支 → Main file path 填 `app.py` → **Deploy**。  
`requirements.txt` 中的 `streamlit>=1.40` 会被自动安装；`.streamlit/config.toml` 已开启 `enableStaticServing = true`。

### 3. 打开固定 URL 并验证

部署完成后使用 Cloud 提供的固定域名访问，例如 `https://<app-name>.streamlit.app/`。学生直接在浏览器打开，不需要安装环境；手机浏览器同理。

请先在页面内依次验证：

1. 点击页面内 ▶ 播放，浏览器能听到声音；
2. 点「导出 MIDI」，下载文件是 `.mid`，文件名包含项目名、调性与 BPM；
3. 点「JSON」下载工程文件，确认是 `.json`；
4. 修改一个和弦，刷新浏览器，和弦仍在（浏览器 LocalStorage）。

## 本地运行

```bash
cd chordlab
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

在本机打开 <http://127.0.0.1:8501>。在这个环境里 Streamlit 安装在 `py -3` 下，因此可使用：

```powershell
py -3 -m streamlit run app.py
```

手机局域网预览（电脑与手机在同一 Wi-Fi）：

```powershell
py -3 -m streamlit run app.py --server.address 0.0.0.0 --server.port 8501
```

然后手机打开 `http://<电脑局域网 IP>:8501`，并按系统提示允许防火墙入站。

## 静态路径降级逻辑

正常路径是 Streamlit 静态服务提供的相对地址：

```text
app/static/index.html
```

如果以后部署在不保留应用路径前缀的反向代理后面，且 iframe 返回 404，可任选一种降级：

- 在网址后追加 `?absolute_static=1`，`app.py` 会用 `st.context.headers` 的 `X-Forwarded-Host` / `X-Forwarded-Proto`（或 `Host`）拼出当前域名的绝对地址；
- 或设置环境变量 `CHORDLAB_STATIC_URL=https://your-domain.example/app/static/index.html`，直接覆盖 iframe 地址。

`static/index.html` 仍然是完全独立的单文件应用，双击即可离线打开，不依赖 Streamlit；Cloud 冷启动或服务维护时可以直接使用本地备份。

## 内容说明

- 12 个主音 × 7 种调式、7 个调内和弦、七和弦/转位/Slash、推荐引擎、9 个进行模板、8 个曲风、A/B 编排、Piano Roll、五轨编曲与鼓组均在前端内部完成。
- 所有音频由浏览器本地合成（钢琴、Karplus–Strong 拨弦吉他、电钢琴、贝斯、长笛、主音与鼓组），不使用付费 API 或外部素材。
- MIDI 导出为 Standard MIDI File Format 1，PPQ 480，包含 Tempo、Time Signature、Track Name、Note On/Off、Delta Time；鼓组使用 MIDI Channel 10。**MIDI 只包含演奏数据，不包含网页音色，也不会直接修改 Logic Pro 工程文件。**
- 吉他指法由前端算法校验实际音高；无法得到可靠按法时会明确提示，不输出错误指法。
- 「保留原有实际音高」换调选项只改变调性标注，不移动已写和弦或旋律；「保留级数关系」才进行整体移调。
- 手机宽度 ≤760px 时，模板、调式、曲风、配器与和弦快捷工具默认折叠；时间轴与钢琴卷帘内部可横向滚动，页面本身不产生横向溢出。

## 已验证与边界

已验证：84 个主音×调式组合的音阶/三和弦/七和弦计算；浏览器端和弦解析、模板载入、推荐策略重排、调性/调式切换、Piano Roll 创建与编辑、播放/暂停/停止/循环、实时 BPM、五条轨道 Solo 音量与 AudioContext 输出、MIDI 文件结构（MThd / Format 1 / 5 轨 / PPQ 480 / Channel 10）及下载、JSON 导入导出、iframe 内 LocalStorage 刷新恢复、390px 视口无页面横向溢出。

未验证：真实 iPhone / Android 实体设备、Safari、Logic Pro 内实际导入、IAC Driver/Web MIDI 实时桥接。MIDI 结构通过文件解析和下载流程验证，但不代表已在 Logic Pro 中试听。MIDI 不含音频音色。
