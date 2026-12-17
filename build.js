#!/usr/bin/env node
// Package only the current static release. No API calls or build dependencies.
'use strict';
const fs = require('node:fs');
const path = require('node:path');
const assert = require('node:assert/strict');
const root = __dirname;
const origin = 'https://www.bermito.in';
const output = path.join(root,'public');
const read = file => fs.readFileSync(path.join(root,file),'utf8');
const names = new Set(['robots.txt','sitemap.xml','journal/feed.xml','404.html','assets/stories.json']);
const siteMap = read('sitemap.xml');
const pages = Array.from(siteMap.matchAll(/<loc>(.*?)<\/loc>/g),m=>new URL(m[1]));
const index = JSON.parse(read('assets/stories.json'));
assert(pages.length===index.length+3, 'Unexpected page count');
assert.equal(new Set(pages.map(p=>p.href)).size,pages.length);
assert(read('robots.txt').includes(origin+'/sitemap.xml'));
for(const page of pages){
  assert(page.origin===origin && page.pathname.endsWith('/'),page.href);
  const file=page.pathname.slice(1)+'index.html';
  const html=read(file);
  assert(html.includes('rel="canonical" href="'+page.href+'"'),file);
  assert(html.includes('href="https://www.ploomi.in/"') && !html.includes('bermito.com/blogs/journal'),file);
  const schema = JSON.parse(html.match(/<script type="application\/ld\+json">(.*?)<\/script>/s)[1]);
  assert(schema['@graph'].find(d=>d.url===page.href),file);
  names.add(file);
}
for(const file of names){
  if(!file.endsWith('.html')) continue;
  for(const m of read(file).matchAll(/(?:src|href|poster)="\/(assets\/[^"?#]+)/g)) names.add(m[1]);
}
for(const m of read('assets/site.css').matchAll(/url\((fonts\/[^)]+)\)/g)) names.add('assets/'+m[1]);
for(const story of index) {
  names.add('assets/'+story.thumb);
  assert(names.has(story.url.slice(1)+'index.html'));
}
names.add('assets/fonts/DM-OFL.txt');
names.add('assets/fonts/F-OFL.txt');
for(const file of names){
  assert(!file.includes('..') && !path.isAbsolute(file),file);
  assert(fs.statSync(path.join(root,file)).size>0,file);
}
fs.rmSync(output,{recursive:true,force:true});
for(const file of names) {
  const target = path.join(output,file);
  fs.mkdirSync(path.dirname(target),{recursive:true});
  fs.copyFileSync(path.join(root,file),target);
}
console.log('Bermito.in ready.',pages.length,'pages,',index.length,'stories,',names.size,'files.');
