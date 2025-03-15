# JUnit チートシート

## 1. JUnitとは？
JUnitはJava用の単体テストフレームワークであり、テストの自動化を容易にするツールです。

| 特徴                 | 説明 |
|----------------------|------|
| **軽量**            | JUnitはシンプルで軽量なテストフレームワーク |
| **アノテーション**  | `@Test` などのアノテーションで簡潔に記述可能 |
| **テストの自動化**  | 自動的にテストを実行し、結果を判定 |
| **統合が容易**      | Eclipse、IntelliJなどのIDEと統合しやすい |

## 2. JUnitのセットアップ
JUnitはMavenやGradleを使用して簡単にプロジェクトに追加できます。

### Mavenの場合
```xml
<dependencies>
    <dependency>
        <groupId>org.junit.jupiter</groupId>
        <artifactId>junit-jupiter-api</artifactId>
        <version>5.8.1</version>
        <scope>test</scope>
    </dependency>
</dependencies>
```

### Gradleの場合
```gradle
dependencies {
    testImplementation 'org.junit.jupiter:junit-jupiter:5.8.1'
}
```

## 3. 基本的なJUnitのアノテーション

| アノテーション | 説明 |
|--------------|------|
| `@Test`      | テストメソッドを示す |
| `@BeforeEach` | 各テストの前に実行される |
| `@AfterEach`  | 各テストの後に実行される |
| `@BeforeAll`  | テストクラスの前に1回だけ実行 |
| `@AfterAll`   | テストクラスの後に1回だけ実行 |
| `@Disabled`   | 特定のテストを無効化 |

## 4. JUnitの基本テストの実装例
```java
import static org.junit.jupiter.api.Assertions.*;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;

class CalculatorTest {
    private Calculator calculator;

    @BeforeEach
    void setUp() {
        calculator = new Calculator();
    }

    @Test
    void testAddition() {
        assertEquals(5, calculator.add(2, 3));
    }
}
```

## 5. 入力と出力の例
```java
@Test
void testMultiplication() {
    int result = calculator.multiply(4, 5);
    assertEquals(20, result);
}
```

**入力:** `calculator.multiply(4, 5)`  
**出力:** `20`

## 6. テストの流れ（Mermaid.js）
```mermaid
sequenceDiagram
    participant Dev as 開発者
    participant JUnit as JUnit フレームワーク
    participant App as アプリケーション
    Dev->>JUnit: テストコードを実行
    JUnit->>App: メソッドを呼び出し
    App-->>JUnit: 実行結果を返す
    JUnit-->>Dev: 結果をレポート
```

## 7. まとめ
- JUnitを利用することで、単体テストを効率的に記述・実行できる
- `@Test` アノテーションを活用して、簡潔にテストを記述可能
- Maven/Gradleを利用すれば簡単に導入できる
- Mermaid.jsを活用すると、テストフローが視覚的に理解しやすい

**以上、JUnitの基本についてのまとめでした！**
