// AccredReady Monday email: Google Apps Script sender.
// Paste this into a NEW Apps Script project owned by the Gmail account that should send it.
// The emails are built by the Supabase edge function "weekly-email"; this script only sends them.
//
// One-time setup:
// 1. Project Settings > Time zone: (GMT+05:30) India Standard Time.
// 2. Project Settings > Script properties: add
//      WEEKLY_URL     = https://tbptllgcjtiiqspxqcde.supabase.co/functions/v1/weekly-email
//      WEEKLY_SECRET  = (the same value as the WEEKLY_EMAIL_SECRET secret in Supabase)
//      TEST_TO        = (your own email address, for the test run)
// 3. Run sendTestToMe once. Google asks for permission the first time. Check your inbox.
// 4. When the test looks right, run createMondayTrigger once. From then on it runs every Monday, 9 to 10 AM.

function callWeekly_(payload) {
  var props = PropertiesService.getScriptProperties();
  var res = UrlFetchApp.fetch(props.getProperty('WEEKLY_URL'), {
    method: 'post',
    contentType: 'application/json',
    headers: { 'x-weekly-secret': props.getProperty('WEEKLY_SECRET') },
    payload: JSON.stringify(payload),
    muteHttpExceptions: true,
  });
  if (res.getResponseCode() !== 200) throw new Error('weekly-email returned ' + res.getResponseCode() + ': ' + res.getContentText());
  return JSON.parse(res.getContentText());
}

function send_(emails) {
  var sent = [];
  emails.forEach(function (e) {
    if (MailApp.getRemainingDailyQuota() < 1) return;
    MailApp.sendEmail({ to: e.to, subject: e.subject, body: e.body, name: 'Dr. Mehul Upadhyay' });
    sent.push({ user_id: e.user_id, hospital_id: e.hospital_id, programme: e.programme });
  });
  return sent;
}

// Sends up to 3 real examples, all to TEST_TO. Nothing is logged.
function sendTestToMe() {
  var to = PropertiesService.getScriptProperties().getProperty('TEST_TO');
  var data = callWeekly_({ action: 'list', test_to: to, limit: 3 });
  send_(data.emails);
  Logger.log('Test emails sent to ' + to + ': ' + data.emails.length);
}

// The real Monday run.
function sendMondayEmails() {
  var data = callWeekly_({ action: 'list' });
  // SKIP_EMAILS (script property): comma list of addresses that never get it.
  var skip = (PropertiesService.getScriptProperties().getProperty('SKIP_EMAILS') || '').toLowerCase().split(',').map(function (s) { return s.trim(); });
  data.emails = data.emails.filter(function (e) { return skip.indexOf(String(e.to).toLowerCase()) === -1; });
  var sent = send_(data.emails);
  if (sent.length) callWeekly_({ action: 'sent', week_start: data.week_start, items: sent });
  Logger.log('Monday emails sent: ' + sent.length + ' of ' + data.emails.length);
}

function createMondayTrigger() {
  ScriptApp.getProjectTriggers().forEach(function (t) {
    if (t.getHandlerFunction() === 'sendMondayEmails') ScriptApp.deleteTrigger(t);
  });
  ScriptApp.newTrigger('sendMondayEmails').timeBased().onWeekDay(ScriptApp.WeekDay.MONDAY).atHour(9).create();
}
