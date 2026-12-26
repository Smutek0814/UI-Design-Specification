// 组件通过自己的脚本地址解析资源，支持直接打开本地 HTML。
(function install(global) {
  const root = new URL('.', document.currentScript.src)
  const registry = new Map()
  const mounts = new WeakMap()
  const pending = new Map()
  const modules = new Map()

  function script(path) {
    if (!pending.has(path)) {
      pending.set(path, new Promise((resolve, reject) => {
        const node = document.createElement('script')
        node.src = new URL(path, root)
        node.onload = resolve
        node.onerror = () => {
          pending.delete(path)
          reject(new Error('无法读取组件文件 '+path))
        }
        document.head.append(node)
      }))
    }
    return pending.get(path)
  }
  const ready = script('catalog.js')
  async function read(id) {
    await ready
    const row = registry.get(id)
    if (!row) throw new Error('未知组件 '+id)
    const style = row.base === 'ux' ? 'base' : row.base
    await Promise.all([script(row.chunk), style && script(style+'.js')])
    const files = modules.get(id)
    if (!files) throw new Error('组件索引与源码版本不一致，请重新构建')
    return style ? {...files, 'theme.css':global.DesignUI.styles[style]} : {...files}
  }
  function documentFor(id, files, options = {}) {
    const row = registry.get(id)
    if (row.platform !== 'web') throw new TypeError('原生组件请通过 Compose 调用')
    const mode = options.theme || 'light'
    const tokens = global.DesignUI.tokens[mode]
    if (!tokens) throw new TypeError('主题应为 light 或 dark')
    const css = files['theme.css'] || ''
    const variables = Object.entries(tokens).map(([key, value]) => '--ui-'+key+':'+value).join(';')
    return `<!doctype html><html data-theme="${mode}"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; img-src data: blob:; font-src data:; form-action 'none'; base-uri 'none'">
<style>${css}
:root, :root[data-theme] { ${variables};color-scheme:${mode};--ux-accent:var(--ui-primary);--ux-accent-ink:var(--ui-onPrimary);--ux-page:var(--ui-page);--ux-ink:var(--ui-ink) }
body{margin:0;min-height:100vh;display:grid;place-items:center;background:var(--ui-page);color:var(--ui-ink)}
:focus-visible{outline:2px solid var(--ui-focus);outline-offset:3px}
@media(prefers-reduced-motion:reduce){*,*::before,*::after{animation-duration:.01ms!important;animation-iteration-count:1!important;transition-duration:.01ms!important}}
</style><body class="${row.base}">${files[row.path]}</body></html>`
  }
  async function mount(target, id, options) {
    if (!(target instanceof Element)) throw new TypeError('请提供有效的挂载容器')
    const request = Symbol(id)
    mounts.set(target, request)
    const files = await read(id)
    if (mounts.get(target) !== request) return null
    const frame = document.createElement('iframe')
    frame.title = registry.get(id).title
    frame.sandbox = 'allow-scripts'
    frame.srcdoc = documentFor(id, files, options)
    frame.style.cssText = 'width:100%;height:100%;min-height:240px;border:0'
    target.replaceChildren(frame)
    return frame
  }
  global.DesignUI = {
    ready, read, mount, documentFor,
    list: () => Array.from(registry.values(), row => ({...row})),
    register(rows, tokens) {
      this.tokens = tokens
      for (const row of rows) registry.set(row.id, row)
    },
    define(block) {
      for (const [id, files] of Object.entries(block)) modules.set(id, files)
    },
    styles: {}
  }
})(window)
