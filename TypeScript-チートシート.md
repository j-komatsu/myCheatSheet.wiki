# TypeScript チートシート

## 1. TypeScriptとは？

### 初学者向けの説明
TypeScript（TS）は、Microsoftが開発したJavaScriptのスーパーセットです。  
JavaScriptのコードに型安全性を追加し、エラーを事前に防ぐことができます。

**主な特徴:**
| 特徴 | 説明 |
|----|----|
| 静的型付け | 変数の型を明示できるので、バグを未然に防げる |
| 最新のJavaScript機能 | ES6+の機能をサポートし、コンパイル時に古いJSへ変換可能 |
| 型推論 | 明示的な型指定がなくても、適切な型を推測 |
| インターフェース | クラスやオブジェクトの形を定義できる |
| クラスベースのオブジェクト指向 | クラスや継承のサポート |

### 専門者向けの説明
TypeScriptはJavaScriptのスーパーセットであり、静的型付け、構造的型システム、および型推論を備えています。型定義を導入することで、コードの保守性と信頼性が向上し、大規模な開発でも安全に利用できます。

## 2. TypeScriptの基本

### 2.1 型の種類
```typescript
let isDone: boolean = false;
let age: number = 30;
let name: string = "Taro";
let list: number[] = [1, 2, 3];
let tuple: [string, number] = ["hello", 10];
let notSure: any = 4;
```

### 2.2 インターフェース
```typescript
interface Person {
  name: string;
  age: number;
}

const user: Person = {
  name: "Taro",
  age: 25,
};
```

## 3. TypeScriptの設定（tsconfig.json）
```json
{
  "compilerOptions": {
    "target": "ES6",
    "module": "CommonJS",
    "strict": true,
    "esModuleInterop": true
  }
}
```

## 4. TypeScriptのレイヤー構造
### 各レイヤーの特徴
| レイヤー | 役割 | 主な技術 |
|----|----|----|
| プレゼンテーション層 | UIを管理 | React, Angular |
| ビジネスロジック層 | データ処理 | TypeScript, Express |
| データアクセス層 | DB操作 | TypeORM, Prisma |

### フロー図（Mermaid.js）
```mermaid
graph TD;
  A[ユーザー入力] --> B[プレゼンテーション層];
  B --> C[ビジネスロジック層];
  C --> D[データアクセス層];
  D -->|DBクエリ| E[データベース];
```

## 5. TypeScriptの実装例

```typescript
function greet(name: string): string {
  return `Hello, ${name}!`;
}

console.log(greet("Taro"));
```

**出力:**
```sh
Hello, Taro!
```

---

