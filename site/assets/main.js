(function () {
  var menu = document.querySelector('.menu'), nav = document.querySelector('header nav');
  if (menu) menu.addEventListener('click', function () {
    var open = nav.classList.toggle('open');
    menu.setAttribute('aria-expanded', open);
  });

  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && nav.classList.contains('open')) { menu.click(); menu.focus(); }
  });

  // Annotated room photos: a dot and its list entry select together
  document.querySelectorAll('.room').forEach(function (room) {
    var btns = room.querySelectorAll('[data-part]');
    function pick(id) {
      btns.forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.part === id); });
      var item = room.querySelector('.parts [data-part="' + id + '"]');
      room.querySelector('.now').innerHTML = item.innerHTML;
    }
    btns.forEach(function (b) { b.addEventListener('click', function () { pick(b.dataset.part); }); });
    pick('0');
  });

  var still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var canWatch = 'IntersectionObserver' in window;
  function all(q) { return Array.prototype.slice.call(document.querySelectorAll(q)); }
  function once(els, done) {
    if (!canWatch) return els.forEach(done);
    var io = new IntersectionObserver(function (seen) {
      seen.forEach(function (x) { if (x.isIntersecting) { done(x.target); io.unobserve(x.target); } });
    }, { rootMargin: '0px 0px -10% 0px' });
    els.forEach(function (el) { io.observe(el); });
  }
  // The element crossing the middle of the screen is the active one
  function follow(els, pick) {
    if (!canWatch) return;
    var io = new IntersectionObserver(function (seen) {
      seen.forEach(function (x) { if (x.isIntersecting) pick(els.indexOf(x.target)); });
    }, { rootMargin: '-55% 0px -40% 0px' });
    els.forEach(function (el) { io.observe(el); });
  }

  // Gentle entrance for content that starts below the screen (wide screens only)
  if (!still && canWatch && innerWidth > 860) {
    var later = all('main section h2, main .intro p, .card, .room, .services li, .split .ticks li, .states li').filter(function (el) {
      return !el.closest('.flow') && el.getBoundingClientRect().top > innerHeight;
    });
    later.forEach(function (el) { el.classList.add('rv'); });
    once(later, function (el) { el.classList.add('in'); });
  }

  once(all('.steps'), function (el) { el.classList.add('drawn'); });

  // What we do
  var links = all('.svc a'), shots = all('.svc-view img');
  if (links.length) {
    var show = function (i) {
      links.forEach(function (a, n) { a.classList.toggle('on', n === i); });
      shots.forEach(function (m, n) { m.classList.toggle('on', n === i); });
    };
    links.forEach(function (a, i) {
      a.addEventListener('pointerenter', function () { show(i); });
      a.addEventListener('focus', function () { show(i); });
    });
    if (matchMedia('(hover: none)').matches) follow(links, show);
    show(0);
  }

  // How we work
  var items = all('.flow li'), layers = all('.drawing [data-from]'), cap = document.querySelector('.drawing figcaption');
  if (items.length) {
    var step = function (i) {
      items.forEach(function (li, n) { li.classList.toggle('on', n === i); });
      layers.forEach(function (g) {
        g.classList.toggle('show', i + 1 >= +g.getAttribute('data-from'));
        if (g.classList.contains('plan')) g.classList.toggle('done', i >= 2);
      });
      cap.textContent = items[i].getAttribute('data-caption');
    };
    step(0);
    if (canWatch) follow(items, step); else step(items.length - 1);
  }

  // Enquiry form: composes a WhatsApp message; nothing is stored or sent by this site
  var form = document.getElementById('enquiry');
  if (form) {
    var want = new URLSearchParams(location.search).get('about');
    if (want) Array.prototype.forEach.call(form.service.options, function (o) {
      if (o.value === want) form.service.value = want;
    });
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var name = form.elements.fullname.value.trim();
      var town = form.place.value.trim();
      var where = [town, form.region.value].filter(Boolean).join(', ');
      var service = form.service.value;
      var details = form.details.value.trim();

      if (e.submitter && e.submitter.value === 'email') {
        var subject = 'Project enquiry: ' + service + ' | ' + name + (town ? ', ' + town : '');
        var body = ['Dear ' + form.getAttribute('data-person') + ',', '',
          'I would like to discuss a project with SDInterior.', '',
          'Name: ' + name, 'Enquiry about: ' + service, 'Location: ' + where, '',
          'Details:', details, '',
          'Please let me know a convenient time to discuss the design, scope and cost.', '',
          'Regards,', name].join('\r\n');
        location.href = 'mailto:' + form.getAttribute('data-email') +
          '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);
        return;
      }
      var text = 'Hello SDInterior, my name is ' + name + '.\nI am interested in: ' + service +
        '\nLocation: ' + where + '\n\n' + details;
      location.href = form.getAttribute('data-wa') + '?text=' + encodeURIComponent(text);
    });
  }
})();
