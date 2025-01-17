# Swagger (OpenAPI 3.0) チートシート

このチートシートは、YAML形式でOpenAPI仕様を記述する際の実践的なガイドを提供します。[Swagger Editor](https://editor.swagger.io/)でコピペして確認可能なサンプルを含んでいます。

---

## **1. 基本構造**
API仕様の基盤となる構造を定義します。APIのバージョン、メタデータ、サーバー情報などを設定します。

```yaml
openapi: 3.0.0
info:
  title: サンプルREST API
  version: 1.0.0
  description: Swaggerドキュメントを用いたサンプルREST API
servers:
  - url: https://api.example.com/v1
    description: 本番環境
  - url: https://staging.example.com/v1
    description: ステージング環境
paths:
  /users:
    get:
      summary: ユーザー一覧を取得
      description: 全てのユーザー情報を取得します
      responses:
        '200':
          description: 正常なレスポンス
          content:
            application/json:
              schema:
                type: array
                items:
                  $ref: '#/components/schemas/User'
components:
  schemas:
    User:
      type: object
      required:
        - id
        - name
      properties:
        id:
          type: integer
          example: 1
        name:
          type: string
          example: John Doe
        email:
          type: string
          format: email
          example: john.doe@example.com
```

---

## **2. パス（Paths）の定義**
パスはAPIエンドポイントを表します。それぞれのエンドポイントにはHTTPメソッドとレスポンスを定義します。

### **GETの例**
リソースを取得します。
```yaml
paths:
  /users:
    get:
      summary: ユーザー一覧を取得
      description: 全てのユーザー情報を取得します
      responses:
        '200':
          description: 正常なレスポンス
          content:
            application/json:
              schema:
                type: array
                items:
                  $ref: '#/components/schemas/User'
components:
  schemas:
    User:
      type: object
      required:
        - id
        - name
      properties:
        id:
          type: integer
          example: 1
        name:
          type: string
          example: John Doe
        email:
          type: string
          format: email
          example: john.doe@example.com
```

### **POSTの例**
新しいリソースを作成します。
```yaml
paths:
  /users:
    post:
      summary: 新しいユーザーを作成
      description: データベースにユーザーを追加します
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/User'
      responses:
        '201':
          description: ユーザーが正常に作成されました
components:
  schemas:
    User:
      type: object
      required:
        - id
        - name
      properties:
        id:
          type: integer
          example: 1
        name:
          type: string
          example: John Doe
        email:
          type: string
          format: email
          example: john.doe@example.com
```

### **DELETEの例**
リソースを削除します。
```yaml
paths:
  /users/{userId}:
    delete:
      summary: ユーザーを削除
      description: ユーザーIDを指定してユーザーを削除します
      parameters:
        - in: path
          name: userId
          required: true
          schema:
            type: integer
          description: 削除するユーザーのID
      responses:
        '204':
          description: ユーザーが正常に削除されました
components:
  schemas:
    User:
      type: object
      required:
        - id
        - name
      properties:
        id:
          type: integer
          example: 1
        name:
          type: string
          example: John Doe
        email:
          type: string
          format: email
          example: john.doe@example.com
```

### **PUTの例**
リソース全体を更新します。
```yaml
paths:
  /users/{userId}:
    put:
      summary: ユーザー情報を更新
      description: ユーザーの情報を全て更新します
      parameters:
        - in: path
          name: userId
          required: true
          schema:
            type: integer
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/User'
      responses:
        '200':
          description: ユーザーが正常に更新されました
components:
  schemas:
    User:
      type: object
      required:
        - id
        - name
      properties:
        id:
          type: integer
          example: 1
        name:
          type: string
          example: John Doe
        email:
          type: string
          format: email
          example: john.doe@example.com
```

### **PATCHの例**
リソースの一部を更新します。
```yaml
paths:
  /users/{userId}:
    patch:
      summary: ユーザー情報の部分更新
      description: ユーザー情報の特定フィールドを更新します
      parameters:
        - in: path
          name: userId
          required: true
          schema:
            type: integer
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/UserPartial'
      responses:
        '200':
          description: ユーザーが部分的に更新されました
components:
  schemas:
    UserPartial:
      type: object
      properties:
        name:
          type: string
          example: Jane Doe
        email:
          type: string
          format: email
          example: jane.doe@example.com
```

---

## **6. 例（Examples）の追加**
リクエストやレスポンスの例を記述します。
```yaml
paths:
  /users:
    get:
      responses:
        '200':
          description: ユーザーリストの取得成功
          content:
            application/json:
              examples:
                example-1:
                  summary: サンプルデータ
                  value:
                    - id: 1
                      name: John Doe
                      email: john.doe@example.com
                    - id: 2
                      name: Jane Doe
                      email: jane.doe@example.com
components:
  schemas:
    User:
      type: object
      required:
        - id
        - name
      properties:
        id:
          type: integer
          example: 1
        name:
          type: string
          example: John Doe
        email:
          type: string
          format: email
          example: john.doe@example.com
```
