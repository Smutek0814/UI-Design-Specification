import { Library } from './Library'
import React, { useEffect, useRef, useState } from 'react'
import { createRoot } from 'react-dom/client'
import { motion, MotionConfig, useReducedMotion } from 'motion/react'
import { Dialog, Slider, ToggleGroup, Tooltip } from 'radix-ui'
import { Switch } from '@upstream/ui/apps/v4/registry/new-york-v4/ui/switch'
import { toast, Toaster } from '@upstream/sonner/src/index'
import EmblaCarousel from '@upstream/embla-carousel/packages/embla-carousel/src/components/EmblaCarousel'
import { source } from './repo.json'
import '@fontsource/anton/latin-400.css'
import '@fontsource/ibm-plex-mono/latin-400.css'
import '@fontsource-variable/space-grotesk/index.css'
import './style.css'

const icons = import.meta.glob(
  '../../../components/upstream/lucide/icons/{arrow-up-right,arrow-down,arrow-left,arrow-right,play,pause,rotate-ccw,copy,expand,shrink,x,check,settings-2,bookmark,sliders-horizontal,chevron-down,move-down,layers,component,sparkles,aperture,search}.svg',
  { eager: true, query: '?raw', import: 'default' },
)
function Icon({ name, size = 18 }) {
  const svg = icons['../../../components/upstream/lucide/icons/' + name + '.svg']
  return (
    <span
      aria-hidden="true"
      className="icon"
      style={{ width: size, height: size }}
      dangerouslySetInnerHTML={{ __html: svg }}
    />
  )
}

const chapters = ['序幕', '组件库', '动效实验', '设计规范']
const tokens = [
  ['signal', '#ff5b32', '强调与选中'],
  ['screen', '#0a0e10', '页面底色'],
  ['paper', '#f6f4ed', '高亮文字'],
  ['quiet', '#afb9bd', '次级信息'],
]
function Copy({ value, label }) {
  const [failed, setFailed] = useState(false)
  async function copy() {
    try {
      await navigator.clipboard.writeText(value)
      setFailed(false)
      toast.success('已复制 ' + value, { id: 'copy' })
    } catch {
      setFailed(true)
    }
  }
  return (
    <>
      <button
        className="copy"
        onClick={copy}
        aria-label={label.startsWith('复制') ? label : '复制' + label}
      >
        {label}
        <Icon name="copy" size={15} />
      </button>
      {failed && (
        <input aria-label="请手动复制" readOnly onFocus={(e) => e.target.select()} value={value} />
      )}
    </>
  )
}
export function Range({ label, value, setValue, min = 0, max = 100, unit = '' }) {
  return (
    <div className="range">
      <div className="readout">
        {label}
        <output>
          {value}
          {unit}
        </output>
      </div>
      <Slider.Root
        className="track"
        min={min}
        max={max}
        value={[value]}
        onValueChange={([n]) => setValue(n)}
      >
        <Slider.Track className="rail">
          <Slider.Range />
        </Slider.Track>
        <Slider.Thumb aria-label={label} aria-valuetext={value + unit} className="thumb" />
      </Slider.Root>
    </div>
  )
}

function Components({ setLight, light }) {
  const [saved, setSaved] = useState(() => {
    try {
      return localStorage.getItem('kinetic.saved') === 'yes'
    } catch {
      return false
    }
  })
  const [api, setApi] = useState(null)
  const [index, setIndex] = useState(0)
  const position = useRef(0)
  const view = useRef(null)
  const still = useReducedMotion()
  useEffect(() => {
    const instance = EmblaCarousel(view.current, {
      loop: false,
      focus: false,
      duration: still ? 0 : 25,
      startSnap: position.current,
    })
    instance.on('select', () => {
      position.current = instance.selectedSnap()
      setIndex(position.current)
    })
    setApi(instance)
    return () => instance.destroy()
  }, [still])
  return (
    <div className="lab">
      <div className="panelHead">
        <Library />
        <small>0{index + 1} / 03</small>
      </div>
      <div className="clip" ref={view}>
        <div className="reel">
          <article aria-hidden={index !== 0} inert={index !== 0}>
            <h2>光线控制</h2>
            <div className="toggle">
              霓虹反射
              <Switch
                className="switch"
                checked={light > 0}
                aria-label="霓虹反射"
                onCheckedChange={(v) => setLight(v ? 65 : 0)}
              />
            </div>
            <Range label="反射强度" value={light} setValue={setLight} unit="%" />
            <small>shadcn/ui · Radix UI</small>
          </article>
          <article aria-hidden={index !== 1} inert={index !== 1}>
            <h2>收藏反馈</h2>
            <button
              className="cta"
              aria-pressed={saved}
              onClick={() => {
                try {
                  localStorage.setItem('kinetic.saved', saved ? 'no' : 'yes')
                } catch {
                  toast.error('浏览器未能写入收藏，请允许本地存储')
                  return
                }
                setSaved(!saved)
                toast(saved ? '已移出收藏' : '已收藏当前镜头', { id: 'save' })
              }}
            >
              <Icon name={saved ? 'check' : 'bookmark'} />
              {saved ? '取消收藏' : '收藏镜头'}
            </button>
            <small>Lucide · Sonner</small>
          </article>
          <article aria-hidden={index !== 2} inert={index !== 2}>
            <h2>对话框</h2>
            <Dialog.Root>
              <Dialog.Trigger className="cta">
                查看摄影信息 <Icon name="arrow-up-right" />
              </Dialog.Trigger>
              <Dialog.Portal>
                <Dialog.Overlay className="veil" />
                <Dialog.Content className="modal">
                  <Dialog.Title>街头摄影</Dialog.Title>
                  <Dialog.Description>
                    雨夜，一名行人撑伞从车灯前经过。展厅以同一张实拍照片贯穿全部章节。
                  </Dialog.Description>
                  <a href="./CREDITS.txt" target="_blank" rel="noreferrer">
                    原图与许可 ↗
                  </a>
                  <Dialog.Close className="round" aria-label="关闭">
                    <Icon name="x" />
                  </Dialog.Close>
                </Dialog.Content>
              </Dialog.Portal>
            </Dialog.Root>
            <small>Radix Dialog · Embla Carousel</small>
          </article>
        </div>
      </div>
      <div className="panelFoot">
        <button
          className="round"
          aria-label="上一个组件"
          onClick={() => api?.goTo((index + 2) % 3, Boolean(still))}
        >
          <Icon name="arrow-left" />
        </button>
        <span>{['开关与滑块', '轻提示', '弹层'][index]}</span>
        <button
          className="round"
          aria-label="下一个组件"
          onClick={() => api?.goTo((index + 1) % 3, Boolean(still))}
        >
          <Icon name="arrow-right" />
        </button>
      </div>
    </div>
  )
}

const timings = { 舒缓: [0.22, 1, 0.36, 1], 匀速: [0, 0, 1, 1], 回弹: [0.35, 1.56, 0.6, 1] }
export function MotionLab({ still }) {
  const [curve, setCurve] = useState('舒缓')
  const [ms, setMs] = useState(540)
  const [iteration, repeat] = useState(0)
  return (
    <div className="lab">
      <div className="panelHead">
        位移曲线 <small>MOTION</small>
      </div>
      <div className="travel">
        <motion.div
          key={curve + iteration + ms}
          initial={{ left: still ? '100%' : '0%' }}
          animate={{ left: '100%' }}
          transition={{ duration: still ? 0 : ms / 1000, ease: timings[curve] }}
        />
      </div>
      <ToggleGroup.Root
        type="single"
        value={curve}
        onValueChange={(v) => v && setCurve(v)}
        aria-label="缓动曲线"
        className="curves"
      >
        {Object.keys(timings).map((c) => (
          <ToggleGroup.Item key={c} value={c}>
            {c}
          </ToggleGroup.Item>
        ))}
      </ToggleGroup.Root>
      <Range label="持续时间" value={ms} setValue={setMs} min={100} max={1500} unit=" ms" />
      <div className="panelFoot">
        <button className="ghost" onClick={() => repeat((n) => n + 1)}>
          <Icon name="rotate-ccw" />
          重播
        </button>
        <Copy
          label="复制 CSS"
          value={
            'transition: transform ' + ms + 'ms cubic-bezier(' + timings[curve].join(', ') + ');'
          }
        />
      </div>
      {still && <p>已启用减少动效，直接显示终点。</p>}
    </div>
  )
}
function Tokens() {
  return (
    <div className="lab">
      <div className="panelHead">
        色彩变量 <small>CSS · 04</small>
      </div>
      {tokens.map(([role, hex, desc]) => (
        <div className="swatch" key={role}>
          <i style={{ backgroundColor: hex }} />
          <div>
            {desc}
            <small>--{role}</small>
          </div>
          <Copy label={hex} value={'--' + role + ': ' + hex + ';'} />
        </div>
      ))}
    </div>
  )
}
function FullScreen() {
  const [full, change] = useState(false)
  useEffect(() => {
    function update() {
      change(Boolean(document.fullscreenElement))
    }
    document.addEventListener('fullscreenchange', update)
    return () => document.removeEventListener('fullscreenchange', update)
  }, [])
  return (
    <Tooltip.Root>
      <Tooltip.Trigger asChild>
        <button
          className="plain"
          aria-label={full ? '退出全屏' : '全屏'}
          onClick={async () => {
            try {
              if (full) await document.exitFullscreen()
              else await document.documentElement.requestFullscreen()
            } catch {
              toast.error('此窗口无法切换全屏')
            }
          }}
        >
          <Icon name={full ? 'shrink' : 'expand'} size={19} />
        </button>
      </Tooltip.Trigger>
      <Tooltip.Portal>
        <Tooltip.Content className="tip" sideOffset={6}>
          {full ? '退出全屏' : '全屏浏览'}
        </Tooltip.Content>
      </Tooltip.Portal>
    </Tooltip.Root>
  )
}

function Exhibition() {
  const still = useReducedMotion()
  const [current, setCurrent] = useState(0)
  const [running, setRunning] = useState(false)
  const [light, setLight] = useState(55)
  const [elapsed, setElapsed] = useState(0)
  const wheelAt = useRef(0)
  const start = useRef(null)
  const last = chapters.length - 1
  const go = (i, auto = false) => {
    if (!auto) setRunning(false)
    setCurrent(Math.min(last, Math.max(0, i)))
    setElapsed(0)
  }

  useEffect(() => {
    if (!running) return
    let frame
    let startTime = performance.now() - elapsed * 5800
    function visibility() {
      if (document.hidden) setRunning(false)
    }
    document.addEventListener('visibilitychange', visibility)
    function tick(now) {
      const t = (now - startTime) / 5800
      if (t >= 1) {
        if (current === last) setRunning(false)
        else go(current + 1, true)
        return
      }
      setElapsed(t)
      frame = requestAnimationFrame(tick)
    }
    frame = requestAnimationFrame(tick)
    return () => {
      document.removeEventListener('visibilitychange', visibility)
      cancelAnimationFrame(frame)
    }
  }, [running, current])
  useEffect(() => {
    function key(event) {
      if (
        document.querySelector('[role=dialog]') ||
        event.target.closest('input,[role=slider],.curves,.reel,textarea')
      )
        return
      if (event.key === 'ArrowRight' || event.key === 'PageDown') go(current + 1)
      if (event.key === 'ArrowLeft' || event.key === 'PageUp') go(current - 1)
      if (event.key === 'Escape') setRunning(false)
    }
    function wheel(e) {
      if (
        document.querySelector('[role=dialog]') ||
        Math.abs(e.deltaY) < 18 ||
        e.ctrlKey ||
        e.target.closest('.lab, [role=dialog]')
      )
        return
      const now = performance.now()
      const gap = now - wheelAt.current
      wheelAt.current = now
      if (gap > 360) go(current + Math.sign(e.deltaY))
    }
    window.addEventListener('keydown', key)
    window.addEventListener('wheel', wheel, { passive: true })
    return () => {
      window.removeEventListener('keydown', key)
      window.removeEventListener('wheel', wheel)
    }
  }, [current])
  function play() {
    if (!running && current === last) go(0, true)
    setRunning(!running)
  }
  function swipe(event) {
    if (!start.current) return
    const dx = start.current.clientX - event.changedTouches[0].clientX
    const dy = start.current.clientY - event.changedTouches[0].clientY
    start.current = null
    if (Math.max(Math.abs(dx), Math.abs(dy)) > 55)
      go(current + Math.sign(Math.abs(dx) > Math.abs(dy) ? dx : dy))
  }
  const names = ['After Hours', '触手可及', '时间曲线', '夜色采样']
  const notes = [
    '',
    '滑动切换组件，试着改变雨夜里的光线。',
    '调节时长与缓动，观察同一段位移如何收尾。',
    '从街景中选出四个颜色角色，点击色值复制变量。',
  ]
  return (
    <div
      className={'stage scene' + current}
      onTouchStart={(e) => {
        start.current = e.target.closest('.lab,button,a') ? null : e.touches[0]
      }}
      onTouchEnd={swipe}
    >
      <div className="picture" aria-hidden="true">
        <div className="camera" style={{ '--step': current, '--light': light / 100 }}>
          <img src="./rain.jpg" fetchPriority="high" alt="" />
        </div>
      </div>
      <header>
        <button className="wordmark" onClick={() => go(0)} aria-label="Kinetic 首页">
          <span className="mark">
            <i />
            <i />
            <i />
          </span>
          KINETIC
        </button>
        <nav aria-label="主导航">
          {chapters.map((c, i) => (
            <button key={c} onClick={() => go(i)} aria-current={i === current ? 'page' : undefined}>
              {c}
            </button>
          ))}
        </nav>
        <div className="links">
          <a href={source} target="_blank" rel="noreferrer">
            GitHub <Icon name="arrow-up-right" size={16} />
          </a>
          <FullScreen />
        </div>
      </header>
      <main>
        <section key={'intro-' + current} className="title" aria-live="polite">
          <div className="kicker">
            <span />{' '}
            {['INTERFACE DESIGN SYSTEM', 'COMPONENTS', 'MOTION LAB', 'DESIGN TOKENS'][current]}
          </div>
          {current === 0 ? (
            <>
              <h1>
                AFTER
                <br />
                HOURS<span>.</span>
              </h1>
              <p>跨平台 UI 组件与交互动效展厅</p>
              <div className="buttons">
                <button className="cta" onClick={() => go(1)}>
                  探索组件 <Icon name="arrow-right" size={20} />
                </button>
                <button className="ghost" onClick={play}>
                  <span className="round">
                    <Icon name={running ? 'pause' : 'play'} size={16} />
                  </span>
                  {running ? '暂停巡览' : '自动巡览'}
                </button>
              </div>
            </>
          ) : (
            <>
              <h1>{names[current]}</h1>
              <p>{notes[current]}</p>
              <button className="ghost skip" onClick={() => go(current === last ? 0 : current + 1)}>
                {current === last ? '回到序幕' : chapters[current + 1]} <Icon name="arrow-right" />
              </button>
            </>
          )}
        </section>
        {current !== 0 && (
          <div
            className="desk"
            key={'example-' + current}
            onPointerDown={() => setRunning(false)}
            onFocus={() => setRunning(false)}
          >
            {current === 1 ? (
              <Components setLight={setLight} light={light} />
            ) : current === 2 ? (
              <MotionLab still={still} />
            ) : (
              <Tokens />
            )}
          </div>
        )}
      </main>
      <footer>
        <div className="timing">
          <button className="plain" onClick={play} aria-label={running ? '暂停播放' : '播放巡览'}>
            <Icon name={running ? 'pause' : 'play'} size={16} />
          </button>
          <b>0{current + 1}</b>
          <div className="timeline">
            {chapters.map((c, i) => (
              <button key={i} aria-label={'前往' + c} onClick={() => go(i)}>
                <span
                  style={{
                    transform:
                      'scaleX(' +
                      (i < current ? 1 : i === current ? (running ? elapsed : 1) : 0) +
                      ')',
                  }}
                />
              </button>
            ))}
          </div>
          <span>04</span>
        </div>
        <button className="down" onClick={() => go(current === last ? 0 : current + 1)}>
          <Icon name="arrow-down" size={16} />
          {current === last ? '返回开场' : '滚动探索'}
        </button>
        <div className="pager">
          <button className="round" aria-label="上一幕" onClick={() => go((current + last) % 4)}>
            <Icon name="arrow-left" />
          </button>
          <button className="round" aria-label="下一幕" onClick={() => go((current + 1) % 4)}>
            <Icon name="arrow-right" />
          </button>
        </div>
      </footer>
      <Toaster theme="dark" position="bottom-center" duration={1800} />
    </div>
  )
}

const host = document.getElementById('root')
if (host)
  createRoot(host).render(
    <MotionConfig reducedMotion="user">
      <Tooltip.Provider>
        <Exhibition />
      </Tooltip.Provider>
    </MotionConfig>,
  )
