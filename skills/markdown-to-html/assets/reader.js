(function () {
  'use strict';
  var toc = document.querySelector('.toc');
  if (toc) {
    toc.open = window.matchMedia('(min-width:801px)').matches;
    toc.addEventListener('click', function (event) {
      var link = event.target.closest('a');
      if (!link || !toc.contains(link)) return;
      toc.querySelectorAll('a[aria-current]').forEach(function (a) { a.removeAttribute('aria-current'); });
      link.setAttribute('aria-current', 'location');
      if (window.matchMedia('(max-width:800px)').matches) toc.open = false;
    });
  }
  function showDefinition(fig, index, reason) {
    fig.dataset.rendered = 'false';
    var view = fig.querySelector('.diagram-view');
    view.textContent = '';
    view.removeAttribute('tabindex');
    fig.querySelector('.diagram-status').textContent = '図 ' + (index + 1) + '：' + reason + '定義を表示しています。';
    fig.querySelector('details').open = true;
  }
  async function renderDiagrams() {
    var figures = Array.from(document.querySelectorAll('.diagram'));
    if (!figures.length) return;
    var initFailure;
    if (!window.mermaid) {
      initFailure = 'Mermaid が読み込まれていません。';
    } else {
      try {
        await window.mermaid.initialize({
          startOnLoad: false, securityLevel: 'strict', suppressErrorRendering: true,
          theme: 'base', layout: 'dagre', look: 'classic', htmlLabels: false,
          fontFamily: '-apple-system, BlinkMacSystemFont, sans-serif',
          themeVariables: { primaryColor: '#eaf3ec', primaryTextColor: '#243b36', primaryBorderColor: '#51836c', lineColor: '#60726b', secondaryColor: '#f5f1e6', tertiaryColor: '#fffefa' }
        });
      } catch (error) {
        initFailure = 'Mermaid の初期化に失敗しました。';
      }
    }
    for (var i = 0; i < figures.length; i += 1) {
      var fig = figures[i];
      if (initFailure) {
        showDefinition(fig, i, initFailure);
        continue;
      }
      try {
        var source = fig.querySelector('pre code').textContent, status = fig.querySelector('.diagram-status');
        var result = await window.mermaid.render('mdhtml-graph-' + i, source);
        fig.querySelector('.diagram-view').innerHTML = result && typeof result.svg === 'string' ? result.svg : '';
        var svg = fig.querySelector('.diagram-view svg');
        if (!svg) {
          showDefinition(fig, i, 'SVG が生成されませんでした。');
          continue;
        }
        if (svg.viewBox && svg.viewBox.baseVal.width) {
          svg.style.width = svg.viewBox.baseVal.width + 'px';
          svg.style.maxWidth = 'none';
          var fitButton = document.createElement('button');
          fitButton.type = 'button';
          fitButton.className = 'diagram-fit';
          fitButton.textContent = '図全体を表示';
          fitButton.setAttribute('aria-pressed', 'false');
          fitButton.addEventListener('click', (function (target, control) {
            return function () {
              var fit = control.getAttribute('aria-pressed') !== 'true';
              target.style.maxWidth = fit ? '100%' : 'none';
              control.setAttribute('aria-pressed', String(fit));
              control.textContent = fit ? '文字を大きく表示' : '図全体を表示';
            };
          }(svg, fitButton)));
          status.after(fitButton);
        }
        fig.dataset.rendered = 'true';
        status.textContent = '図 ' + (i + 1) + '：収まらない部分は横にスクロールできます。';
        fig.querySelector('details').open = false;
      } catch (error) {
        showDefinition(fig, i, '描画できませんでした。');
      }
    }
    document.documentElement.dataset.diagramsComplete = 'true';
  }
  renderDiagrams();
}());
