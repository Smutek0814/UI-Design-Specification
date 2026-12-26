for (const container of document.querySelectorAll('[data-ui]')) {
  const theme = matchMedia('(prefers-color-scheme:dark)').matches ? 'dark' : 'light'
  DesignUI.mount(container, container.dataset.ui, {theme}).catch(error => {
    container.textContent = error.message
  })
}
