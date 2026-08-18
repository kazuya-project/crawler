// background.js
// Listens for messages from content scripts to trigger file downloads.

chrome.runtime.onMessage.addListener((message, sender, sendResponse) => {
  if (message.action === 'download' && message.url && message.filename) {
    chrome.downloads.download({
      url: message.url,
      filename: message.filename,
      saveAs: true // Prompt user for save location
    }, downloadId => {
      if (chrome.runtime.lastError) {
        console.error('Download failed:', chrome.runtime.lastError);
        sendResponse({ success: false, error: chrome.runtime.lastError.message });
      } else {
        console.log('Download started, ID:', downloadId);
        sendResponse({ success: true, downloadId });
      }
    });
    // Return true to indicate we will send response asynchronously
    return true;
  }
});
