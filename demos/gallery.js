// 收藏图形和筛选逻辑改编自 Lucian #022、#292，MIT © 2026 Seokwoooo
// 许可全文见 ../components/licenses/lucian.txt
const paths = {
  photos: 'M4 3h16a1 1 0 0 1 1 1v16a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1ZM3 17l5-5 4 4 3-3 6 6M16 8a1.5 1.5 0 1 1-3 0 1.5 1.5 0 1 1 3 0',
  albums: 'M5 3h14M3 7h18v14H3zM7 17l4-4 3 3 2-2 2 2',
  heart: 'M26 45S5 33 5 18.5C5 11.6 10.4 7 16.4 7c4.3 0 7.6 2.3 9.6 5.6C28 9.3 31.3 7 35.6 7 41.6 7 47 11.6 47 18.5 47 33 26 45 26 45z',
  search:'M17 10a7 7 0 1 1-14 0 7 7 0 1 1 14 0m-2 5 6 6',
  left:'M15 5l-7 7 7 7', right:'M9 5l7 7-7 7',
  info:'M22 12a10 10 0 1 1-20 0 10 10 0 1 1 20 0M12 11v6m0-10v.4',
  grid:'M3 3h7v7H3zM14 3h7v7h-7zM3 14h7v7H3zM14 14h7v7h-7z',
  list:'M3 5h2m4 0h12M3 12h2m4 0h12M3 19h2m4 0h12',
  sort:'M6 3v18l-4-4m4 4 4-4M18 21V3l-4 4m4-4 4 4',
  mountain:'M2 20 11 4l6 10 2-3 4 9H2ZM8 10l3 2 3-2',
  check:'M5 12l4 4 10-10',
  signal:'M3 20v-2m6 2v-7m6 7V8m6 12V3',
  wifi:'M2 8Q12 0 22 8M6 12Q12 7 18 12M10 16Q12 14 14 16M12 19v.1',
  battery:'M2 7h18v10H2zM23 11v2M5 10h12v4H5z'
}
function icon(name) {
  const heart = name === 'heart'
  return `<svg aria-hidden="true" viewBox="0 0 ${heart ? 52 : 24} ${heart ? 52 : 24}">
    <path d="${paths[name]}" stroke-width="${heart ? 3.6 : 1.8}"/></svg>`
}

const photos = [
  ['雪峰初照','山野','霞光照在雪峰上，山脚是深色的松林'],
  ['潮汐','水岸','白浪冲向浅色沙滩'],
  ['夏日山丘','草木','草坡上的独树和积云'],
  ['沙脊','山野','光影交错的金色沙丘'],
  ['林间雾','草木','雾气笼罩的针叶林'],
  ['静水','水岸','湖面上漂着一艘白帆船'],
  ['风中花田','草木','蓝天下盛开的粉色花朵'],
  ['山下小屋','山野','岩峰脚下的红色木屋'],
  ['落日余晖','水岸','夕阳映在海面上']
].map(([title, album, alt], id) => ({id, title, album, alt, src: `photos/${id}.webp`}))
const albums = [...new Set(photos.map(p => p.album))]
const favorites = new Set([0, 4, 8])
const $ = selector => document.querySelector(selector)
const sections = $('#sections')
const tiles = $('.tiles')
const filters = $('.filters')
const library = $('#library')
const viewer = $('#viewer')
const search = document.createElement('input')
search.type = 'search'
search.placeholder = '搜索照片或相册'
search.setAttribute('aria-label', search.placeholder)
search.oninput = render
let platform, mobile, section, album, current, opener
let results = []
let reversed = false

function start() {
  platform = ['windows','ios','android','macos'].find(id => location.hash === '#' + id) || 'windows'
  mobile = ['ios','android'].includes(platform)
  document.body.className = platform + (mobile ? ' mobile' : ' desktop')
  for (const link of $('#platforms').children) {
    link.setAttribute('aria-current', link.hash === '#' + platform ? 'page' : 'false')
  }
  const status = `<div class="status" aria-hidden="true">9:41<span>${icon('signal')}${icon('wifi')}${icon('battery')}</span></div>`
  const brand = `<span class="brand">${icon('mountain')}风光相册</span>`
  $('header').innerHTML = mobile ? status : platform === 'windows'
    ? brand + '<span class="caption" aria-hidden="true">─　 □　 ×</span>'
    : '<span class="lights" aria-hidden="true"></span>' + brand
  const nav = [['photos','图库'],['heart','个人收藏'],['albums','相册']]
  if (mobile) nav.push(['search','搜索'])
  sections.innerHTML = nav.map(([key,label]) =>
    `<button data-section="${key}"><span>${icon(key)}</span>${label}</button>`).join('')
  if (!mobile) {
    $('header').append(search)
    sections.insertAdjacentHTML('beforeend', '<h2>我的相册</h2>' + albumButtons())
  }
  search.value = ''
  reversed = false
  tiles.classList.remove('list')
  $('#tools').innerHTML = `<button id="sort" aria-label="反转排序" aria-pressed="false">${icon('sort')}</button>
    <button id="layout" aria-label="列表视图" aria-pressed="false">${icon('list')}</button>`
  $('#sort').onclick = e => {
    reversed = !reversed
    e.currentTarget.setAttribute('aria-pressed', reversed)
    render()
  }
  $('#layout').onclick = e => {
    const list = tiles.classList.toggle('list')
    e.currentTarget.setAttribute('aria-pressed', list)
    e.currentTarget.innerHTML = icon(list ? 'grid' : 'list')
  }
  $('#back').innerHTML = icon('left') + (mobile ? '返回' : '')
  $('#like').innerHTML = icon('heart')
  $('#info').innerHTML = icon('info')
  $('#prev').innerHTML = icon('left')
  $('#next').innerHTML = icon('right')
  selectSection(platform === 'android' ? 'albums' : 'photos')
  if (platform === 'macos') openPhoto(0, false)
}

function albumButtons() {
  return albums.map(name => {
    const group = photos.filter(p => p.album === name)
    return `<button data-album="${name}"><img src="${group[0].src}" alt="">
      <span>${name}</span><small>${group.length}</small></button>`
  }).join('')
}

function selectSection(key, name = '') {
  section = key
  album = name
  search.value = ''
  viewer.hidden = true
  library.hidden = false
  if (mobile) {
    if (key === 'search') $('.title').after(search)
    else search.remove()
  }
  filters.innerHTML = ['全部', ...albums].map(label =>
    `<button aria-pressed="${(name || '全部') === label}">${label}</button>`).join('')
  render()
  $('section').scrollTop = 0
  if (key === 'search') search.focus()
}

function render() {
  const query = search.value.trim().toLowerCase()
  const showAlbums = section === 'albums' && !album && !query
  const featured = platform === 'ios' && section === 'photos' && !album && !query && !reversed
  for (const button of sections.querySelectorAll('button')) {
    const selected = button.dataset.album ? button.dataset.album === album :
      button.dataset.section === section && !(album && section === 'albums' && !mobile)
    button.setAttribute('aria-current', selected ? 'page' : 'false')
  }
  $('#heading').textContent = query ? '搜索结果' :
    ({photos:'图库', heart:'个人收藏', albums:album || '相册', search:'搜索'})[section]
  $('#tools').hidden = showAlbums
  filters.hidden = showAlbums || platform === 'ios' || section === 'albums'
  results = photos.filter(p => (section !== 'heart' || favorites.has(p.id))
    && (!album || p.album === album) && (p.title + p.album + p.alt).includes(query))
  if (reversed) results.reverse()
  $('#count').textContent = showAlbums ? `${albums.length} 个相册` : `${results.length} 张照片`
  tiles.classList.toggle('albums', showAlbums)
  tiles.classList.toggle('featured', featured)
  if (showAlbums) {
    tiles.innerHTML = albumButtons()
    if (platform === 'android' && favorites.size) {
      const cover = photos[[...favorites].at(-1)]
      $('#count').textContent = '4 个相册'
      tiles.insertAdjacentHTML('beforeend', `<button data-section="heart"><img src="${cover.src}" alt="">
        <span>个人收藏</span><small>${favorites.size}</small></button>`)
    }
    return
  }
  tiles.innerHTML = results.map((p, i) => {
    const liked = favorites.has(p.id)
    return `<button data-id="${p.id}" aria-label="查看${p.title}${liked ? '，已收藏' : ''}">
      <img alt="" src="${p.src}">
      ${featured && i === 0 ? '<span class="feature">今日精选<b>' + p.title + '</b></span>' : ''}
      <span class="meta">${p.title}<small>${p.album}</small></span>
      ${liked ? icon('heart') : ''}</button>`
  }).join('')
  if (!results.length) {
    tiles.innerHTML = `<div class="empty">${icon('photos')}
      <p>${query || album ? '没有匹配的照片' : '还没有收藏的照片'}</p>
      <button>查看全部照片</button></div>`
    $('.empty button').onclick = () => {
      selectSection('photos')
      $('#heading').tabIndex = -1
      $('#heading').focus()
    }
  }
}

for (const parent of [sections, tiles]) {
  parent.onclick = event => {
    const button = event.target.closest('button')
    if (!button || button.closest('.empty')) return
    const {id, section, album} = button.dataset
    if (id !== undefined) openPhoto(Number(id))
    else {
      selectSection(section || 'albums', album)
      if (!button.isConnected) sections.querySelector('[aria-current=page]')?.focus()
    }
  }
}
filters.onclick = event => {
  const button = event.target.closest('button')
  if (!button) return
  album = button.textContent === '全部' ? '' : button.textContent
  for (const chip of filters.children) chip.setAttribute('aria-pressed', chip === button)
  render()
}

function openPhoto(id, focus = true) {
  opener = tiles.querySelector(`[data-id="${id}"]`)
  library.hidden = true
  viewer.hidden = false
  showDetails(platform === 'macos')
  $('#strip').innerHTML = results.map(p =>
    `<button aria-label="${p.title}" data-id="${p.id}"><img src="${p.src}" alt=""></button>`).join('')
  displayPhoto(id)
  if (focus) $('#back').focus({preventScroll:true})
}

function displayPhoto(id) {
  current = id
  const p = photos[id]
  $('#photo').src = p.src
  $('#photo').alt = p.alt
  $('#like').setAttribute('aria-pressed', favorites.has(id))
  $('.bar strong').textContent = p.title
  $('#details').innerHTML = `<h2>照片信息　${results.indexOf(p)+1} / ${results.length}</h2><h3>${p.title}</h3><p>${p.alt}</p>
    <dl><dt>相册</dt><dd>${p.album}</dd><dt>格式</dt><dd>WebP</dd>
    <dt>尺寸</dt><dd id="size"></dd></dl>`
  $('#photo').onload = event => {
    const {naturalWidth, naturalHeight} = event.target
    $('#size').textContent = naturalWidth + ' × ' + naturalHeight
  }
  for (const tile of $('#strip').children) tile.setAttribute('aria-current', Number(tile.dataset.id) === id)
  $('#strip [aria-current=true]').scrollIntoView({block:'nearest', inline:'nearest'})
  $('#prev').disabled = $('#next').disabled = results.length < 2
}
function showDetails(show) {
  $('#details').hidden = !show
  $('#info').setAttribute('aria-expanded', show)
}
function move(step) {
  const i = results.findIndex(p => p.id === current)
  displayPhoto(results[(i + step + results.length) % results.length].id)
}
$('#like').onclick = () => {
  if (favorites.has(current)) favorites.delete(current)
  else favorites.add(current)
  $('#like').setAttribute('aria-pressed', favorites.has(current))
}
$('#strip').onclick = event => {
  const tile = event.target.closest('button')
  if (tile) displayPhoto(Number(tile.dataset.id))
}
$('#info').onclick = () => showDetails($('#details').hidden)
$('#prev').onclick = () => move(-1)
$('#next').onclick = () => move(1)
$('#back').onclick = () => {
  viewer.hidden = true
  library.hidden = false
  render()
  const target = tiles.querySelector(`[data-id="${opener.dataset.id}"]`) ||
    tiles.querySelector('button') || $('#sort')
  target.focus()
}
document.addEventListener('keydown', event => {
  if (event.isComposing) return
  if (!viewer.hidden) {
    if (event.key === 'ArrowLeft') move(-1)
    if (event.key === 'ArrowRight') move(1)
    if (event.key === 'Escape') $('#back').click()
  } else if ((event.ctrlKey || event.metaKey) && event.key.toLowerCase() === 'f') {
    event.preventDefault()
    if (mobile) selectSection('search')
    else search.focus()
  }
})
window.addEventListener('hashchange', start)
start()
