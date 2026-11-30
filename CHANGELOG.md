# Changelog — Audio V4

- 将完整 Demo 改为编辑停止后自动预渲染。
- 五条离线音轨合并为单一立体声 AudioBuffer。
- 正常运输播放仅创建一个 AudioBufferSourceNode。
- 轨道音量、Mute、Solo 纳入缓存键并在编辑后重新渲染。
- 编辑时暂停正在播放的 Demo；生成完成后再允许播放。
- 初始演示工程打开后自动预渲染。
- 保留原有试听、钢琴卷帘、MIDI 导出和项目保存。
