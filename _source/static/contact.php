<?php
// Simple contact handler. Set $LIVE = true at launch to send email.
$LIVE = false;
$TO = 'mcgeheeelectric@aol.com';
$back = './contact-us/';
if ($_SERVER['REQUEST_METHOD'] !== 'POST' || !empty($_POST['website'])) { header("Location: $back"); exit; }
$f = fn($k) => trim(strip_tags($_POST[$k] ?? ''));
$name=$f('name'); $phone=$f('phone'); $email=filter_var($f('email'), FILTER_VALIDATE_EMAIL) ?: ''; $city=$f('city'); $msg=$f('message');
$ok = false;
if ($LIVE && $name && $phone && $msg) {
  $body = "Name: $name\nPhone: $phone\nEmail: $email\nCity: $city\n\n$msg\n";
  $headers = 'From: website@' . preg_replace('/^www\./','',$_SERVER['HTTP_HOST']) . ($email ? "\r\nReply-To: $email" : '');
  $ok = mail($TO, 'Website estimate request from ' . $name, $body, $headers);
}
?><!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Thank you | McGehee Electric</title><link rel="stylesheet" href="css/style.css"></head>
<body><main class="wrap narrow prose" style="padding:48px 16px"><h1><?= $ok ? 'Thank you!' : ($LIVE ? 'Something went wrong' : 'Form not active yet') ?></h1>
<p><?= $ok ? 'We received your request and will get back to you within 24 hours.' : 'Please call us at <a href="tel:+13342735500">(334) 273-5500</a> or email <a href="mailto:mcgeheeelectric@aol.com">mcgeheeelectric@aol.com</a>.' ?></p>
<p><a class="btn btn-accent" href="./">Back to home</a></p></main></body></html>
