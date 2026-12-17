(() => {
  'use strict';
  const $ = (selector, scope = document) => scope.querySelector(selector);
  const $$ = (selector, scope = document) => [...scope.querySelectorAll(selector)];
  const menu = $('.menubar');
  document.addEventListener('click', event => {
    if (!menu.contains(event.target) || event.target.closest('a')) menu.open = false;
  });
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape' && menu.open) {
      menu.open = false;
      $('summary', menu).focus();
    }
  });
  menu.addEventListener('focusout', event => {
    if (event.relatedTarget && !menu.contains(event.relatedTarget)) menu.open = false;
  });
  if ($('.home')) {
    const formerSections = { '#roastery':'', '#process':'#process', '#process-select':'#selection',
      '#process-roast':'#roasting', '#process-taste':'#tasting' };
    if (Object.hasOwn(formerSections, location.hash)) location.replace('/roastery/' + formerSections[location.hash]);
  }

  // Preserve Indian scripts and fold Latin accent marks for cafe/café.
  function normal(value) {
    return value.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').normalize('NFC')
      .replace(/[^\p{L}\p{M}\p{N}]+/gu, ' ').trim()
      .replace(/കോഴിക്കോട്|(?:^|\b)calicut\b/gu,'kozhikode')
      .replace(/\bpour\s*over\b/g,'pour over')
      .replace(/\bprivate\s*labell?(?:ing)?\b/g,'private label');
  }
  const topicKey = label => normal(label).replaceAll(' ', '-');
  const tokens = query => normal(query).split(' ').filter(Boolean);
  function indexStory(story) {
    return {...story, primary:normal(story.title),
      details:normal([story.deck,story.keywords,story.topic].join(' ')),
      full:normal([story.title,story.deck,story.keywords,story.topic,story.text].join(' '))};
  }
  function score(story,query) {
    if (!query.trim()) return 1;
    const words=tokens(query);
    if (!words.length || !words.every(word=>story.full.includes(word))) return 0;
    let points=story.primary.includes(normal(query)) ? 50 : 1;
    for (const word of words) {
      if (story.primary.includes(word)) points+=6;
      if (story.details.includes(word)) points+=2;
    }
    return points;
  }
  function showDirect(scope, query) {
    const box = $('.direct',scope);
    const q = normal(query);
    box.replaceChildren();
    const shortcuts = [
      [/\b(sample box|sampler|discovery (set|box))\b/,'Build a sample box at Bermito','https://bermito.com/collections/all?view=sample-box'],
      [/\b(cafe samples?|wholesale samples?|ploomi samples?|paid samples?)\b/,'Request café samples from Ploomi','https://www.ploomi.in/samples/'],
      [/\b(private label|own label|ploomi|wholesale)\b/,'Visit Ploomi for wholesale coffee','https://www.ploomi.in/'],
      [/\b(kozhikode|roastery)\b/,'Our roastery in Kozhikode','/roastery/']
    ];
    const hit = shortcuts.find(([pattern])=>pattern.test(q));
    box.hidden=!hit;
    if (hit) {
      const link=document.createElement('a');
      link.className='under';
      link.href=hit[2];
      link.textContent=hit[1] + (hit[2].startsWith('https:')?' ↗':'');
      box.append(link);
    }
    return Boolean(hit);
  }
  let catalog;
  function loadCatalog() {
    if (!catalog) catalog = fetch('/assets/stories.json').then(response => {
      if (!response.ok) throw new Error('unavailable');
      return response.json();
    }).then(entries => entries.map(indexStory)).catch(() => { catalog = undefined; return []; });
    return catalog;
  }
  const popup = $('.search-popup');
  const quick = $('#quick');
  const status = $('.quick-status');
  const list = $('.suggestions');
  function quickResults(entries) {
    const query = quick.value.trim();
    list.replaceChildren();
    const shortcut = showDirect(popup, query);
    if (!entries.length) {
      status.textContent = 'Open the journal to browse all stories';
      const link = document.createElement('a');
      link.href='/journal/';
      link.textContent = 'Browse the journal';
      list.append(link);
      return;
    }
    const results = entries.map(story=>({story,points:score(story,query)}))
      .filter(row=>row.points>0).sort((a,b)=>b.points-a.points).map(row=>row.story);
    status.hidden = Boolean(shortcut && !results.length);
    status.textContent = query ? results.length + (results.length === 1 ? ' story' : ' stories') : 'Browse stories';
    if (!results.length && !shortcut) {
      const message = document.createElement('p');
      message.textContent = 'No stories found. Try Kerala, brewing or café.';
      list.append(message);
    }
    for (const story of results) {
      const item = document.createElement('a');
      item.href=story.url;
      const photo = document.createElement('img');
      photo.alt='';
      photo.src='/assets/'+story.thumb;
      photo.width=73;
      photo.height=50;
      const info = document.createElement('div');
      const tag = document.createElement('span');
      tag.textContent=story.topic;
      info.append(tag,document.createTextNode(story.title));
      item.append(photo,info);
      list.append(item);
    }
  }
  const journalSearch = $('#find input');
  if (typeof popup.showModal === 'function') {
    $('.lookup').addEventListener('click', async event => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      menu.open = false;
      if (journalSearch) {
        journalSearch.focus();
        journalSearch.select();
        return;
      }
      popup.showModal();
      quick.focus();
      quick.select();
      status.textContent = 'Finding stories…';
      quickResults(await loadCatalog());
    });
    $('.close',popup).addEventListener('click',()=>popup.close());
    popup.addEventListener('click',evt=>{ if (evt.target === popup) popup.close(); });
    quick.addEventListener('input',async()=>quickResults(await loadCatalog()));
    window.addEventListener('pageshow', () => { if (popup.open) popup.close(); });
  }
  if (journalSearch) {
    const filters = $$('.topics button');
    const cards = $$('#stories article');
    const matches = new Map(cards.map(card => [card,indexStory({
      title:$('h2',card).textContent, deck:$('p',card).textContent, topic:card.dataset.topic
    })]));
    const empty = $('.empty');
    let selection = '';
    function update(refreshURL=true) {
      const q = journalSearch.value.trim();
      let total=0;
      for (const button of filters) button.setAttribute('aria-pressed',String(button.dataset.filter===selection));
      const shortcut = showDirect($('.archive'),q);
      const order=cards.map(card=>({card,points:score(matches.get(card),q)}));
      if (q) order.sort((a,b)=>b.points-a.points);
      const grid=$('#stories');
      for (const [i,{card,points}] of order.entries()) {
        if (grid.children[i]!==card) grid.insertBefore(card,grid.children[i]);
        card.hidden=Boolean((selection && card.dataset.topic!==selection) || !points);
        if (!card.hidden) total++;
      }
      $('#stories').classList.toggle('filtered', Boolean(selection || q));
      $('.count').textContent= total + (total===1?' story':' stories');
      empty.hidden = total>0 || (shortcut && !selection);
      if (refreshURL) {
        const url = new URL(location.href);
        if (q) url.searchParams.set('q',q); else url.searchParams.delete('q');
        if (selection) url.searchParams.set('topic',topicKey(selection)); else url.searchParams.delete('topic');
        history.replaceState(null,'',url);
      }
    }
    const restore = () => {
      const params = new URLSearchParams(location.search);
      journalSearch.value=(params.get('q') || '').slice(0,100);
      selection=filters.find(b=>topicKey(b.dataset.filter)===params.get('topic'))?.dataset.filter || '';
      update(false);
    };
    for (const button of filters) button.addEventListener('click',()=>{
      selection=button.dataset.filter;
      update();
    });
    journalSearch.addEventListener('input',()=>update());
    journalSearch.form.addEventListener('submit', e=>{e.preventDefault();update();});
    $('button',empty).addEventListener('click',()=>{
      journalSearch.value='';
      selection='';
      update();
      filters[0].focus();
    });
    restore();
    loadCatalog().then(entries=>{
      for (const card of cards) {
        const data=entries.find(s=>s.url===$('a',card).getAttribute('href'));
        if (data) matches.set(card,data);
      }
      update(false);
    });
    window.addEventListener('popstate',restore);
    window.addEventListener('pageshow',restore);
    if (location.hash==='#find') journalSearch.focus();
  }
  const copy = $('.share');
  if (copy && navigator.clipboard) {
    copy.hidden=false;
    let reset;
    copy.addEventListener('click',async()=>{
      const label = $('span',copy);
      const link = location.origin+location.pathname+(dose?'?dose='+dose.value+'#recipe':'');
      try {
        await navigator.clipboard.writeText(link);
        label.textContent='Link copied';
      } catch {
        label.textContent='Select this link';
        let manual = $('.manual-link');
        if (!manual) {
          manual=document.createElement('input');
          manual.className='manual-link';
          manual.readOnly=true;
          manual.setAttribute('aria-label','Story link');
          copy.after(manual);
        }
        manual.value=link;
        manual.focus();
        manual.select();
      }
      clearTimeout(reset);
      reset=setTimeout(()=>{label.textContent='Copy link';},2600);
    });
  }
  const dose = $('#dose');
  if (dose) {
    const preset=Number(new URL(location.href).searchParams.get('dose'));
    if (Number.isInteger(preset) && preset>=10 && preset<=40) dose.value=String(preset);
    function calculate() {
      const grams=Number(dose.value);
      $('#grams').value=grams+' g';
      for (const weight of $$('[data-weight]')) weight.textContent=(Number(weight.dataset.weight)*grams)+' g';
      dose.setAttribute('aria-valuetext',grams+' grams');
      $('#wet').textContent=(grams*3)+' g';
      $('#half').textContent=(grams*8)+' g';
      $('#total').textContent=(grams*16)+' g';
      for (const button of $$('[data-dose]')) button.setAttribute('aria-pressed',String(Number(button.dataset.dose)===grams));
    }
    dose.addEventListener('input',calculate);
    for (const button of $$('[data-dose]')) button.addEventListener('click',()=>{
      dose.value=button.dataset.dose;
      calculate();
    });
    calculate();
    window.addEventListener('pageshow',calculate);
  }
  const calculator = $('[data-costs]');
  if (calculator) {
    const rupees=new Intl.NumberFormat('en-IN',{style:'currency',currency:'INR'});
    function compare() {
      const values=$$('fieldset',calculator).map(row=>{
        const fields=$$('input',row);
        const valid=fields.every(field=>field.validity.valid);
        const [perKg,dose]=fields.map(field=>field.valueAsNumber);
        const amount=valid ? Math.round(perKg*dose/10) : null;
        $('output',row).value=valid?rupees.format(amount/100):'—';
        return amount;
      });
      const [a,b]=values;
      $('.cost-result',calculator).textContent=values.includes(null) ?
        'Enter a positive price and dose for each coffee.' : a===b ?
        'Both coffees cost the same per drink.' :
        'Coffee '+(a<b?'A':'B')+' costs '+rupees.format(Math.abs(a-b)/100)+' less per drink.';
    }
    calculator.addEventListener('input',compare);
    window.addEventListener('pageshow',compare);
    compare();
  }
})();
