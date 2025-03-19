<html>
<body>
<!--StartFragment--><html><head></head><body><h1>Node.jsの概要</h1>
<h2>初学者向け説明</h2>
<h3>Node.jsとは？</h3>
<p>Node.jsは、JavaScriptをサーバーサイドで実行できる環境です。<br>通常、JavaScriptはWebブラウザ上で動作しますが、Node.jsを使うことでサーバーでも動作させることができます。</p>
<h3>Node.jsの特徴</h3>

特徴 | 説明
-- | --
非同期処理 | Node.jsは非同期I/Oを採用しており、高速な処理が可能です。
シングルスレッド | イベントループを活用して効率的に処理を行います。
JavaScript | フロントエンドと共通の言語で開発ができます。
豊富なパッケージ | npm（Node Package Manager）を使って、多くのライブラリを利用可能です。


<h3>簡単なコード例</h3>
<p>Node.jsの基本的なコードとして、簡単なHTTPサーバーを作成してみます。</p>
<pre><code class="language-javascript">const http = require('http');
const server = http.createServer((req, res) =&gt; {
    res.writeHead(200, {'Content-Type': 'text/plain'});
    res.end('Hello, World!\n');
});
server.listen(3000, () =&gt; {
    console.log('Server running at http://localhost:3000/');
});
</code></pre>
<p>上記のコードを実行すると、<code inline="">http://localhost:3000/</code> にアクセスすると「Hello, World!」と表示されるサーバーが立ち上がります。</p>
<hr>
<h2>専門者向け説明</h2>
<h3>Node.jsのアーキテクチャ</h3>
<p>Node.jsは、以下のような仕組みで動作します。</p>
<pre><code class="language-mermaid">graph LR;
  Client -- Request --&gt; EventLoop;
  EventLoop -- Dispatch --&gt; WorkerThreads;
  WorkerThreads -- Response --&gt; Client;
</code></pre>
<ul>
<li><strong>Event Loop</strong>: シングルスレッドで非同期処理を管理します。</li>
<li><strong>Worker Threads</strong>: 複雑な計算やブロッキング処理が必要な場合に利用します。</li>
<li><strong>Non-blocking I/O</strong>: I/O処理をノンブロッキングで実行し、高いパフォーマンスを実現します。</li>
</ul>
<h3>Node.jsのモジュールシステム</h3>
<p>Node.jsでは、モジュールを活用してコードを分割・管理します。</p>
<h4>コモンJSモジュール</h4>
<pre><code class="language-javascript">// module.js
module.exports = function greet(name) {
    return `Hello, ${name}!`;
};

// main.js
const greet = require('./module');
console.log(greet('Alice'));
</code></pre>
<h4>ESモジュール</h4>
<pre><code class="language-javascript">// module.mjs
export function greet(name) {
    return `Hello, ${name}!`;
}

// main.mjs
import { greet } from './module.mjs';
console.log(greet('Bob'));
</code></pre>
<h3>イベント駆動モデル</h3>
<p>Node.jsはイベント駆動型のアーキテクチャを採用しています。</p>
<pre><code class="language-javascript">const EventEmitter = require('events');
const myEmitter = new EventEmitter();

myEmitter.on('event', () =&gt; {
    console.log('イベントが発生しました！');
});

myEmitter.emit('event');
</code></pre>
<p>このように、イベントを登録し、emit()で発火させることで非同期処理を管理できます。</p>
<h3>まとめ</h3>
<p>Node.jsは非同期処理を得意とするサーバーサイドJavaScriptの実行環境です。パフォーマンスの最適化やアーキテクチャ設計を意識することで、高速なWebアプリケーションを構築できます。</p></body></html><!--EndFragment-->
</body>
</html>