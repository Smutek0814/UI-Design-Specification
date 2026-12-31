import React, { useEffect, useRef, useState } from 'react'
import { Dialog } from 'radix-ui'

let catalog
function loadCatalog() {
  if (!catalog) {
    catalog = new Promise((resolve, reject) => {
      const script = document.createElement('script')
      script.src = './components/index.js'
      script.onload = () =>
        window.DesignUI.ready.then(() => resolve(window.DesignUI.list()), reject)
      script.onerror = () => reject(new Error('组件资源载入失败'))
      document.head.appendChild(script)
    }).catch((error) => {
      catalog = null
      throw error
    })
  }
  return catalog
}

function Preview({ item }) {
  const host = useRef(null)
  const [source, setSource] = useState('')
  const [error, setError] = useState(false)
  const [code, setCode] = useState(false)
  const [dark, setDark] = useState(true)
  const [retry, setRetry] = useState(0)
  const web = item.platform === 'web'
  useEffect(() => {
    let ignore = false
    const view = host.current
    setError(false)
    const ui = window.DesignUI
    setSource('')
    async function render() {
      if (web && !code) {
        await ui.mount(view, item.id, { theme: dark ? 'dark' : 'light' })
        return
      }
      const files = await ui.read(item.id)
      if (!ignore)
        setSource(
          Object.entries(files)
            .map(([file, text]) => file + '\n\n' + text)
            .join('\n\n'),
        )
    }
    render().catch(() => {
      if (!ignore) setError(true)
    })
    return () => {
      ignore = true
    }
  }, [item, code, dark, retry, web])

  return (
    <section className="preview">
      <small>
        {item.source} / {item.id}
      </small>
      <h3>{item.title}</h3>
      <div className="actions">
        {web && <button onClick={() => setCode(!code)}>{code ? '返回预览' : '查看源码'}</button>}
        {web && !code && (
          <button onClick={() => setDark(!dark)}>{dark ? '切换浅色' : '切换深色'}</button>
        )}
      </div>
      {error ? (
        <button onClick={() => setRetry((n) => n + 1)}>载入失败，点此重试</button>
      ) : code || !web ? (
        <pre tabIndex={0}>{source || '正在读取源码…'}</pre>
      ) : (
        <div className="host" key={item.id + dark} ref={host} />
      )}
    </section>
  )
}
function Search() {
  const [rows, setRows] = useState(null)
  const [failed, setFailed] = useState(false)
  const [id, choose] = useState(null)
  const [query, search] = useState('')
  const [limit, show] = useState(25)
  function fetch() {
    setFailed(false)
    loadCatalog()
      .then(setRows)
      .catch(() => setFailed(true))
  }
  useEffect(fetch, [])
  if (failed) return <button onClick={fetch}>索引读取失败，重新加载</button>
  if (!rows) return <p>正在载入组件目录…</p>
  const term = query.trim().toLowerCase()
  const hits = rows.filter((row) =>
    [row.id, row.title, row.group, row.tags, row.platform].join(' ').toLowerCase().includes(term),
  )
  const selected = hits.find((row) => row.id === id) ?? hits[0]
  return (
    <>
      <div className="query">
        <input
          aria-label="搜索组件"
          type="search"
          autoFocus
          placeholder="按名称、编号或分类搜索"
          value={query}
          onChange={(e) => {
            search(e.target.value)
            choose(null)
            show(25)
          }}
        />
        <small role="status">{hits.length.toLocaleString('en-US')} 项</small>
      </div>
      {selected ? (
        <div className="results">
          <div className="matches" key={query}>
            {hits.slice(0, limit).map((row) => (
              <button key={row.id} aria-pressed={selected === row} onClick={() => choose(row.id)}>
                {row.title}
                <small>{row.id}</small>
              </button>
            ))}
            {limit < hits.length && <button onClick={() => show(limit + 25)}>加载更多</button>}
          </div>
          <Preview key={selected.id} item={selected} />
        </div>
      ) : (
        <p>没有匹配项，试试「开关」或「button」。</p>
      )}
    </>
  )
}
export function Library() {
  return (
    <Dialog.Root>
      <Dialog.Trigger className="libraryLink">
        浏览全部组件 <span aria-hidden="true">↗</span>
      </Dialog.Trigger>
      <Dialog.Portal>
        <Dialog.Overlay className="veil" />
        <Dialog.Content className="modal library">
          <Dialog.Title>组件目录</Dialog.Title>
          <Dialog.Description>
            Web 片段可直接操作。Compose 条目展示原生用法与源码。
          </Dialog.Description>
          <Dialog.Close className="round" aria-label="关闭目录">
            ×
          </Dialog.Close>
          <Search />
        </Dialog.Content>
      </Dialog.Portal>
    </Dialog.Root>
  )
}
