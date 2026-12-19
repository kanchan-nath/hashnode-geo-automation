const SHEET_NAME = "Hashnode GEO Pipeline";

function getTargetSheet() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  return ss.getSheetByName(SHEET_NAME) || ss.getSheets()[0] || null;
}

function doGet(e) {
  const sheet = getTargetSheet();
  if (!sheet) {
    return ContentService.createTextOutput(JSON.stringify({ error: "Sheet not found: " + SHEET_NAME }))
      .setMimeType(ContentService.MimeType.JSON);
  }

  const data = sheet.getDataRange().getValues();
  if (data.length < 2) {
    return ContentService.createTextOutput(JSON.stringify([]))
      .setMimeType(ContentService.MimeType.JSON);
  }

  const headers = data[0].map(h => String(h).trim());
  const rows = [];
  for (let i = 1; i < data.length; i++) {
    const obj = { row_number: i + 1 };
    headers.forEach((h, idx) => {
      obj[h] = data[i][idx];
    });
    rows.push(obj);
  }

  return ContentService.createTextOutput(JSON.stringify(rows))
    .setMimeType(ContentService.MimeType.JSON);
}

function doPost(e) {
  const body = JSON.parse((e && e.postData && e.postData.contents) || "{}");
  const sheet = getTargetSheet();
  if (!sheet) {
    return ContentService.createTextOutput(JSON.stringify({ ok: false, error: "Sheet not found" }))
      .setMimeType(ContentService.MimeType.JSON);
  }

  const rowNum = Number(body.row_number);
  if (!rowNum || rowNum < 2) {
    return ContentService.createTextOutput(JSON.stringify({ ok: false, error: "Invalid row_number" }))
      .setMimeType(ContentService.MimeType.JSON);
  }

  const headers = sheet.getRange(1, 1, 1, sheet.getLastColumn()).getValues()[0].map(h => String(h).trim());
  const colIndex = {};
  headers.forEach((h, idx) => { colIndex[h] = idx + 1; });

  const updatableFields = [
    "Cover_Image_URL",
    "Status",
    "Hashnode_Post_URL",
    "Hashnode_Post_ID",
    "Published_At",
    "Error_Log"
  ];

  updatableFields.forEach((field) => {
    if (body[field] !== undefined && colIndex[field]) {
      sheet.getRange(rowNum, colIndex[field]).setValue(body[field]);
    }
  });

  return ContentService.createTextOutput(JSON.stringify({ ok: true, row_number: rowNum }))
    .setMimeType(ContentService.MimeType.JSON);
}
