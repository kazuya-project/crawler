// contentScript.js
// This script injects a button that, when clicked, collects hrefs from elements with class "chapter-item"
// and provides a downloadable list of those URLs.

function collectChapterLinks() {
  const items = document.getElementsByClassName('chapter-item');
  if (!items.length) {
    console.log('No chapter-item elements found.');
    return;
  }

  const urls = [];
  for (let i = 0; i < items.length; i++) {
    const item = items[i];
    if (item.children && item.children.length > 1 && item.children[1].href) {
      urls.push(item.children[1].href);
    }
  }

  if (!urls.length) {
    console.log('No hrefs extracted from chapter-item elements.');
    return;
  }

  const blob = new Blob([urls.join('\n')], { type: 'text/plain' });
  const objectUrl = URL.createObjectURL(blob);

  // Send to background for download
  chrome.runtime.sendMessage({ action: 'download', url: objectUrl, filename: 'chapter_links.txt' }, response => {
    console.log('Download request sent.', response);
  });

  // Create on-page clickable link
  const link = document.createElement('a');
  link.href = objectUrl;
  link.download = 'chapter_links.txt';
  link.textContent = 'Download Chapter Links';
  link.style.display = 'inline-block';
  link.style.marginTop = '8px';
  const existing = document.getElementById('chapter-links-download');
  if (existing) existing.remove();
  link.id = 'chapter-links-download';
  document.body.appendChild(link);
}

function injectButton() {
  const btn = document.createElement('button');
  btn.textContent = 'Collect Chapter Links';
  btn.style.position = 'fixed';
  btn.style.bottom = '20px';
  btn.style.right = '20px';
  btn.style.zIndex = 9999;
  btn.addEventListener('click', collectChapterLinks);
  const existing = document.getElementById('collect-chapter-links-btn');
  if (existing) existing.remove();
  btn.id = 'collect-chapter-links-btn';
  document.body.appendChild(btn);
}

// Run injection when script loads
injectButton();
