# Spring Security

# Spring Security - DevSecOps における適用 & セキュアな CI/CD パイプラインの構築

## 🔍 目次

| セクション | 説明 |
|------------|------------------------------------------------|
| [DevSecOps における Spring Security の適用](#1-devsecops-における-spring-security-の適用) | セキュリティを統合した開発プロセス |
| [セキュアな CI/CD パイプラインの構築](#2-セキュアな-cicd-パイプラインの構築) | CI/CD にセキュリティチェックを統合 |
| [フォームログインとOAuth認証の設定](#フォームログインとoauth認証の設定) | 認証方式の基本設定 |
| [JWTを用いた認証の実装](#jwtを用いた認証の実装) | トークンベース認証の適用 |
| [認可（Authorization）設定の詳細](#認可authorization設定の詳細) | アクセス制御の詳細設定 |
| [RBAC（ロールベースアクセス制御）の実装](#rbacロールベースアクセス制御の実装) | ユーザー権限管理の適用 |
| [Spring Security のカスタム認証プロバイダ](#spring-security-のカスタム認証プロバイダ) | カスタム認証ロジックの実装 |
| [多要素認証（MFA）の実装](#多要素認証mfaの実装) | セキュリティ強化のための追加認証 |
| [セッション管理とRemember-Me認証](#セッション管理とremember-me認証) | ユーザーセッションの管理 |
| [CORS設定とセキュリティヘッダーのカスタマイズ](#cors設定とセキュリティヘッダーのカスタマイズ) | クロスオリジンリクエストの管理 |
| [API セキュリティ（Rate Limiting、CSRF対策）](#api-セキュリティrate-limitingcsrf対策) | API のセキュリティ対策 |
| [WebSocket でのセキュリティ対策](#websocket-でのセキュリティ対策) | WebSocket 通信のセキュリティ |
| [OAuth2.0 + JWT を使った認証・認可](#oauth20--jwt-を使った認証認可) | OAuth2.0 と JWT の統合 |
| [クラウド環境での Spring Security のベストプラクティス](#クラウド環境での-spring-security-のベストプラクティス) | クラウド環境におけるセキュリティ |
| [Kubernetes 環境での Spring Security の管理](#kubernetes-環境での-spring-security-の管理) | Kubernetes での認証管理 |
| [Serverless（AWS Lambda, Azure Functions）でのセキュリティ対策](#serverlessaws-lambda-azure-functionsでのセキュリティ対策) | サーバーレス環境でのセキュリティ |
| [マイクロサービス環境における Spring Security の適用](#マイクロサービス環境における-spring-security-の適用) | 分散アーキテクチャでの適用 |
| [Istio / Service Mesh との統合によるセキュリティ強化](#istio--service-mesh-との統合によるセキュリティ強化) | Service Mesh を活用した認証強化 |
| [Zero Trust Architecture（ゼロトラスト）の実装](#zero-trust-architectureゼロトラストの実装) | ゼロトラスト環境の実現 |
| [セキュリティ監視とログ管理のベストプラクティス](#セキュリティ監視とログ管理のベストプラクティス) | ログ管理と異常検知 |
| [AI を活用したセキュリティ異常検知](#ai-を活用したセキュリティ異常検知) | AI を活用した攻撃検出 |
| [脅威インテリジェンス（Threat Intelligence）との連携](#脅威インテリジェンスthreat-intelligenceとの連携) | 最新の脅威情報との統合 |
| [DevSecOps における Spring Security の適用](#devsecops-における-spring-security-の適用) | DevSecOps への組み込み |
| [セキュアな CI/CD パイプラインの構築](#セキュアな-cicd-パイプラインの構築) | CI/CD におけるセキュリティ |
| [クラウドネイティブセキュリティのベストプラクティス](#クラウドネイティブセキュリティのベストプラクティス) | クラウドネイティブ環境での適用 |
| [AI を活用した DevSecOps の最適化](#ai-を活用した-devsecops-の最適化) | AI によるセキュリティ最適化 |

## 1. DevSecOps における Spring Security の適用

DevSecOps（Development, Security, Operations）は、開発プロセスにセキュリティを統合するアプローチです。

| 項目 | 説明 |
|------|------------------------------------------------|
| **シフトレフト（Shift Left）** | 開発の早い段階でセキュリティを適用 |
| **自動化テスト** | セキュリティテスト（SAST, DAST, SCA）を CI/CD に組み込む |
| **コンテナセキュリティ** | Docker イメージの脆弱性スキャンを実施 |
| **ゼロトラスト** | 認証・認可を常に検証し、信頼せず監視 |

---
  
  ## 1. DevSecOps における Spring Security の適用
  
  DevSecOps（Development, Security, Operations）は、開発プロセスにセキュリティを統合するアプローチです。
  
  | 項目 | 説明 |
  |------|------------------------------------------------|
  | **シフトレフト（Shift Left）** | 開発の早い段階でセキュリティを適用 |
  | **自動化テスト** | セキュリティテスト（SAST, DAST, SCA）を CI/CD に組み込む |
  | **コンテナセキュリティ** | Docker イメージの脆弱性スキャンを実施 |
  | **ゼロトラスト** | 認証・認可を常に検証し、信頼せず監視 |
  
  ---

## 1. Spring Securityとは？

Spring Security（スプリング セキュリティ）は、Spring Frameworkを基盤としたアプリケーションの**認証**と**認可**を管理するセキュリティフレームワークです。

| 特徴             | 説明 |
|-----------------|------------------------------------------------|
| **認証(Authentication)** | ユーザーのIDとパスワードを検証する |
| **認可(Authorization)** | ユーザーがどのリソースにアクセスできるか制御する |
| **カスタマイズ性** | フィルターやカスタム認証などを独自実装可能 |
| **Springとの統合** | Spring Bootと連携し、簡単に導入できる |

## 2. 基本設定

### (1) Spring Boot での導入

まず、Spring Securityを利用するために、以下の依存関係を `pom.xml` に追加します。

```xml
<dependency>
    <groupId>org.springframework.boot</groupId>
    <artifactId>spring-boot-starter-security</artifactId>
</dependency>
```

Spring Bootでは、デフォルトで**全てのエンドポイントが保護**され、Basic認証が有効になります。

### (2) YAML設定による基本的なユーザー登録

```yaml
spring:
  security:
    user:
      name: admin
      password: secret
```

この設定をすると、デフォルトのBasic認証で `admin / secret` でログインできます。

### (3) Javaによる設定

```java
@Configuration
@EnableWebSecurity
public class SecurityConfig {

    @Bean
    public SecurityFilterChain securityFilterChain(HttpSecurity http) throws Exception {
        http
            .authorizeHttpRequests(auth -> auth
                .requestMatchers("/admin").hasRole("ADMIN")
                .anyRequest().authenticated()
            )
            .formLogin()
            .and()
            .httpBasic();
        return http.build();
    }
}
```

## 3. 認証と認可の仕組み

Mermaid.jsを使って、Spring Securityのリクエストフローを図示します。

```mermaid
sequenceDiagram
    participant User
    participant Browser
    participant SpringSecurity
    participant Server

    User->>Browser: アクセス要求
    Browser->>SpringSecurity: 認証情報を送信
    SpringSecurity->>Server: 認証情報チェック
    Server->>SpringSecurity: 認証結果を返す
    SpringSecurity->>Browser: 認可チェック
    Browser->>User: 成功ならコンテンツを表示
```

## 4. 実装例

### (1) カスタムユーザーデータの認証

```java
@Service
public class CustomUserDetailsService implements UserDetailsService {
    @Override
    public UserDetails loadUserByUsername(String username) throws UsernameNotFoundException {
        if ("user".equals(username)) {
            return User.withUsername(username)
                    .password(new BCryptPasswordEncoder().encode("password"))
                    .roles("USER")
                    .build();
        }
        throw new UsernameNotFoundException("User not found");
    }
}
```

### (2) カスタムフィルターの導入

```java
@Component
public class CustomAuthenticationFilter extends OncePerRequestFilter {
    @Override
    protected void doFilterInternal(HttpServletRequest request, HttpServletResponse response, FilterChain filterChain) 
            throws ServletException, IOException {
        // 認証処理
        filterChain.doFilter(request, response);
    }
}
```

## 5. たとえ話で理解する

### 🔒 **「Spring Securityはレストランの入り口」**

- **認証（Authentication）** → 入店するための「予約確認」
- **認可（Authorization）** → 「予約あり」かどうか、VIP席が必要かの判断
- **フィルター（Filter）** → 入り口のスタッフが服装チェックをする

---

## 6. まとめ

Spring Securityは、認証と認可の管理を行う強力なフレームワークです。  
設定を変更すれば、Basic認証、フォーム認証、JWT認証など様々な認証方法を実装できます。

---

**📌 次のステップ**
- フォームログインとOAuth認証の設定
- JWTを用いた認証の実装


---

# Spring Security - 認証方式

## 1. フォームログインの設定

Spring Security で **フォームログイン** を設定するには、以下のように `HttpSecurity` をカスタマイズします。

```java
@Configuration
@EnableWebSecurity
public class SecurityConfig {

    @Bean
    public SecurityFilterChain securityFilterChain(HttpSecurity http) throws Exception {
        http
            .authorizeHttpRequests(auth -> auth
                .anyRequest().authenticated()
            )
            .formLogin(form -> form
                .loginPage("/login") // カスタムログインページの指定
                .permitAll()
            )
            .logout(logout -> logout.permitAll());
        return http.build();
    }
}
```

### (1) カスタムログインページの作成

```java
@Controller
public class LoginController {
    @GetMapping("/login")
    public String showLoginPage() {
        return "login"; // login.html を表示
    }
}
```

### (2) `login.html`

```html
<form method="post" action="/login">
    <input type="text" name="username" placeholder="ユーザー名" required>
    <input type="password" name="password" placeholder="パスワード" required>
    <button type="submit">ログイン</button>
</form>
```

---

## 2. OAuth2 認証の設定

Spring Security で OAuth2 ログインを実装するには、 `spring-boot-starter-oauth2-client` を追加します。

### (1) `pom.xml` に依存関係を追加

```xml
<dependency>
    <groupId>org.springframework.boot</groupId>
    <artifactId>spring-boot-starter-oauth2-client</artifactId>
</dependency>
```

### (2) セキュリティ設定

```java
@Configuration
@EnableWebSecurity
public class SecurityConfig {

    @Bean
    public SecurityFilterChain securityFilterChain(HttpSecurity http) throws Exception {
        http
            .authorizeHttpRequests(auth -> auth
                .anyRequest().authenticated()
            )
            .oauth2Login(); // OAuth2ログインを有効化
        return http.build();
    }
}
```

### (3) `application.yml` に OAuth2 プロバイダー設定

```yaml
spring:
  security:
    oauth2:
      client:
        registration:
          google:
            client-id: {GoogleのクライアントID}
            client-secret: {Googleのクライアントシークレット}
```

この設定により、Google の OAuth2 認証を利用できるようになります。

---

## 3. JWT を用いた認証

### (1) JWT とは？
JWT（JSON Web Token）は、クライアントとサーバー間の認証情報を**トークン**として管理する方式です。

### (2) 依存関係の追加

```xml
<dependency>
    <groupId>io.jsonwebtoken</groupId>
    <artifactId>jjwt</artifactId>
    <version>0.11.5</version>
</dependency>
```

### (3) JWTの生成と検証

```java
import io.jsonwebtoken.*;
import io.jsonwebtoken.security.Keys;
import java.util.Date;
import javax.crypto.SecretKey;

public class JwtUtil {
    private static final SecretKey key = Keys.secretKeyFor(SignatureAlgorithm.HS256);

    public static String generateToken(String username) {
        return Jwts.builder()
            .setSubject(username)
            .setIssuedAt(new Date())
            .setExpiration(new Date(System.currentTimeMillis() + 86400000)) // 1日
            .signWith(key)
            .compact();
    }

    public static Jws<Claims> validateToken(String token) {
        return Jwts.parserBuilder().setSigningKey(key).build().parseClaimsJws(token);
    }
}
```

### (4) フィルターでJWT認証を実装

```java
@Component
public class JwtAuthenticationFilter extends OncePerRequestFilter {
    @Override
    protected void doFilterInternal(HttpServletRequest request, HttpServletResponse response, FilterChain filterChain)
            throws ServletException, IOException {
        String token = request.getHeader("Authorization");
        if (token != null && token.startsWith("Bearer ")) {
            token = token.substring(7);
            try {
                Jws<Claims> claims = JwtUtil.validateToken(token);
                String username = claims.getBody().getSubject();
                // 認証成功時の処理
            } catch (JwtException e) {
                response.sendError(HttpServletResponse.SC_UNAUTHORIZED);
                return;
            }
        }
        filterChain.doFilter(request, response);
    }
}
```

---

## 4. まとめ

- **フォームログイン**: HTMLフォームを利用した一般的な認証
- **OAuth2認証**: Googleなどの外部サービスを用いた認証
- **JWT認証**: トークンベースのセキュアな認証

**📌 次のステップ**
- 認可（Authorization）設定の詳細
- RBAC（ロールベースアクセス制御）の実装

---

# Spring Security - 認可（Authorization）

## 1. 認可とは？

認可（Authorization）は、**ユーザーがどのリソースにアクセスできるかを制御する仕組み** です。
Spring Security では、URL・メソッドレベル・ロールベースなど様々な認可方式を提供します。

---

## 2. URLベースの認可設定

Spring Security では、`HttpSecurity` を使用してURL単位でアクセス制御が可能です。

```java
@Configuration
@EnableWebSecurity
public class SecurityConfig {

    @Bean
    public SecurityFilterChain securityFilterChain(HttpSecurity http) throws Exception {
        http
            .authorizeHttpRequests(auth -> auth
                .requestMatchers("/admin/**").hasRole("ADMIN") // 管理者のみ許可
                .requestMatchers("/user/**").hasAnyRole("USER", "ADMIN") // ユーザーと管理者許可
                .anyRequest().authenticated()
            )
            .formLogin()
            .and()
            .logout();
        return http.build();
    }
}
```

### 設定のポイント
- `/admin/**` は **ADMIN ロールのユーザー** のみアクセス可能
- `/user/**` は **USER または ADMIN** のユーザーがアクセス可能
- それ以外のエンドポイントは **認証済みのユーザーのみ** 許可

---

## 3. メソッドレベルの認可設定

Spring Security では、アノテーションを使ってメソッド単位でアクセス制御が可能です。

### (1) `@PreAuthorize` を使う方法
```java
@Service
public class UserService {
    
    @PreAuthorize("hasRole('ADMIN')")
    public void deleteUser(Long userId) {
        // 管理者のみ削除可能
    }
}
```

### (2) `@Secured` を使う方法
```java
@Secured("ROLE_ADMIN")
public void updateUser(Long userId) {
    // 管理者のみ更新可能
}
```

### (3) `@RolesAllowed` を使う方法
```java
@RolesAllowed({"ROLE_USER", "ROLE_ADMIN"})
public void viewUser(Long userId) {
    // ユーザーまたは管理者が実行可能
}
```

---

## 4. RBAC（ロールベースアクセス制御）の実装

RBAC（Role-Based Access Control）は、ユーザーの役割（ロール）に応じてアクセス権を付与する方式です。

### (1) ユーザーとロールの定義
```java
@Entity
public class User {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    private String username;
    private String password;

    @ElementCollection(fetch = FetchType.EAGER)
    private List<String> roles;
}
```

### (2) ユーザーの認証情報を提供する `UserDetailsService`
```java
@Service
public class CustomUserDetailsService implements UserDetailsService {
    
    @Autowired
    private UserRepository userRepository;
    
    @Override
    public UserDetails loadUserByUsername(String username) throws UsernameNotFoundException {
        User user = userRepository.findByUsername(username)
                .orElseThrow(() -> new UsernameNotFoundException("User not found"));
        
        return User.withUsername(user.getUsername())
                .password(user.getPassword())
                .roles(user.getRoles().toArray(new String[0]))
                .build();
    }
}
```

### (3) RBACを適用する `SecurityConfig`
```java
@Configuration
@EnableWebSecurity
public class SecurityConfig {

    @Bean
    public SecurityFilterChain securityFilterChain(HttpSecurity http) throws Exception {
        http
            .authorizeHttpRequests(auth -> auth
                .requestMatchers("/admin/**").hasRole("ADMIN")
                .requestMatchers("/user/**").hasAnyRole("USER", "ADMIN")
                .anyRequest().authenticated()
            )
            .formLogin()
            .and()
            .logout();
        return http.build();
    }
}
```

---

## 5. まとめ

- **URLベース認可** → `authorizeHttpRequests()` を使ってアクセス制御
- **メソッドレベル認可** → `@PreAuthorize` などのアノテーションで制御
- **RBAC（ロールベースアクセス制御）** → ユーザーのロールに応じた認可

**📌 次のステップ**
- Spring Security のカスタム認証プロバイダ
- 多要素認証（MFA）の実装

---

# Spring Security - カスタム認証プロバイダ & 多要素認証（MFA）

## 1. カスタム認証プロバイダとは？

Spring Security の **カスタム認証プロバイダ（AuthenticationProvider）** は、独自の認証ロジックを実装するための仕組みです。

### (1) 認証プロバイダの作成

```java
@Component
public class CustomAuthenticationProvider implements AuthenticationProvider {
    
    @Override
    public Authentication authenticate(Authentication authentication) throws AuthenticationException {
        String username = authentication.getName();
        String password = authentication.getCredentials().toString();

        if ("user".equals(username) && "password".equals(password)) {
            return new UsernamePasswordAuthenticationToken(username, password, List.of(new SimpleGrantedAuthority("ROLE_USER")));
        } else {
            throw new BadCredentialsException("Invalid credentials");
        }
    }

    @Override
    public boolean supports(Class<?> authentication) {
        return UsernamePasswordAuthenticationToken.class.isAssignableFrom(authentication);
    }
}
```

### (2) 認証プロバイダを適用

```java
@Configuration
@EnableWebSecurity
public class SecurityConfig {
    
    @Autowired
    private CustomAuthenticationProvider customAuthenticationProvider;

    @Bean
    public AuthenticationManager authenticationManager(HttpSecurity http) throws Exception {
        return http.getSharedObject(AuthenticationManagerBuilder.class)
                .authenticationProvider(customAuthenticationProvider)
                .build();
    }

    @Bean
    public SecurityFilterChain securityFilterChain(HttpSecurity http) throws Exception {
        http
            .authorizeHttpRequests(auth -> auth.anyRequest().authenticated())
            .formLogin();
        return http.build();
    }
}
```

---

## 2. 多要素認証（MFA）の実装

### (1) MFAの概要

多要素認証（MFA, Multi-Factor Authentication）は、**パスワード + 追加の認証要素（OTP、SMS認証など）** を組み合わせてセキュリティを強化する方式です。

### (2) OTP（ワンタイムパスワード）を用いたMFA実装

**(1) Google Authenticatorを使う場合のライブラリ追加**

```xml
<dependency>
    <groupId>com.warrenstrange</groupId>
    <artifactId>googleauth</artifactId>
    <version>1.4.0</version>
</dependency>
```

**(2) OTPの生成ロジック**

```java
import com.warrenstrange.googleauth.GoogleAuthenticator;
import com.warrenstrange.googleauth.GoogleAuthenticatorKey;
import com.warrenstrange.googleauth.GoogleAuthenticatorQRGenerator;

@Service
public class OtpService {
    private final GoogleAuthenticator gAuth = new GoogleAuthenticator();

    public String generateSecretKey() {
        GoogleAuthenticatorKey key = gAuth.createCredentials();
        return key.getKey();
    }

    public boolean verifyCode(String secretKey, int code) {
        return gAuth.authorize(secretKey, code);
    }
}
```

**(3) MFAの認証フロー**

```java
@RestController
@RequestMapping("/mfa")
public class MfaController {
    @Autowired
    private OtpService otpService;

    private final Map<String, String> userSecrets = new HashMap<>();

    @PostMapping("/generate")
    public String generateMfaKey(@RequestParam String username) {
        String secretKey = otpService.generateSecretKey();
        userSecrets.put(username, secretKey);
        return "Secret Key: " + secretKey;
    }

    @PostMapping("/verify")
    public ResponseEntity<String> verifyMfa(@RequestParam String username, @RequestParam int otp) {
        String secretKey = userSecrets.get(username);
        if (secretKey != null && otpService.verifyCode(secretKey, otp)) {
            return ResponseEntity.ok("MFA 認証成功");
        } else {
            return ResponseEntity.status(HttpStatus.UNAUTHORIZED).body("MFA 認証失敗");
        }
    }
}
```

---

## 3. まとめ

- **カスタム認証プロバイダ** を実装し、独自の認証ロジックを追加可能
- **MFA（多要素認証）** を導入し、OTP認証を組み合わせてセキュリティを強化

**📌 次のステップ**
- セッション管理とRemember-Me認証
- CORS設定とセキュリティヘッダーのカスタマイズ

---

# Spring Security - セッション管理 & CORS設定

## 1. セッション管理

Spring Security では、**セッション管理** をカスタマイズすることで、セッション固定攻撃の防止や同時ログインの制御が可能です。

### (1) セッション管理の設定

```java
@Configuration
@EnableWebSecurity
public class SecurityConfig {

    @Bean
    public SecurityFilterChain securityFilterChain(HttpSecurity http) throws Exception {
        http
            .sessionManagement(session -> session
                .sessionCreationPolicy(SessionCreationPolicy.IF_REQUIRED) // 必要に応じてセッションを作成
                .maximumSessions(1) // 同時ログインを1つに制限
                .expiredUrl("/session-expired") // セッションが切れた場合のリダイレクト先
            )
            .authorizeHttpRequests(auth -> auth.anyRequest().authenticated())
            .formLogin()
            .and()
            .logout();
        return http.build();
    }
}
```

### 設定のポイント
- `SessionCreationPolicy.IF_REQUIRED`：必要に応じてセッションを作成
- `maximumSessions(1)`：同じアカウントでの同時ログインを1つに制限
- `expiredUrl("/session-expired")`：セッションが切れた際のリダイレクト先を指定

---

## 2. Remember-Me認証

Remember-Me（記憶ログイン）は、ユーザーがブラウザを閉じた後もログイン状態を保持できる機能です。

### (1) 設定方法

```java
@Configuration
@EnableWebSecurity
public class SecurityConfig {
    
    @Bean
    public SecurityFilterChain securityFilterChain(HttpSecurity http) throws Exception {
        http
            .authorizeHttpRequests(auth -> auth.anyRequest().authenticated())
            .formLogin()
            .and()
            .rememberMe(remember -> remember
                .key("uniqueAndSecret") // キーの指定
                .tokenValiditySeconds(86400) // 1日（24時間）
            )
            .logout();
        return http.build();
    }
}
```

### 設定のポイント
- `key("uniqueAndSecret")`：Remember-Me用のキーを設定
- `tokenValiditySeconds(86400)`：トークンの有効期間を24時間に設定

---

## 3. CORS 設定

CORS（Cross-Origin Resource Sharing）は、異なるオリジン間でのリクエストを制御する仕組みです。

### (1) `CorsFilter` の適用

```java
@Configuration
public class CorsConfig {
    
    @Bean
    public CorsFilter corsFilter() {
        UrlBasedCorsConfigurationSource source = new UrlBasedCorsConfigurationSource();
        CorsConfiguration config = new CorsConfiguration();
        
        config.setAllowedOrigins(List.of("http://localhost:3000", "https://example.com")); // 許可するオリジン
        config.setAllowedMethods(List.of("GET", "POST", "PUT", "DELETE")); // 許可するHTTPメソッド
        config.setAllowedHeaders(List.of("Authorization", "Content-Type"));
        config.setAllowCredentials(true);
        
        source.registerCorsConfiguration("/**", config);
        return new CorsFilter(source);
    }
}
```

### 設定のポイント
- `setAllowedOrigins()`：許可するオリジンを指定
- `setAllowedMethods()`：許可するHTTPメソッドを指定
- `setAllowedHeaders()`：リクエストで送信可能なヘッダーを指定
- `setAllowCredentials(true)`：クレデンシャル（認証情報）の送信を許可

### (2) `HttpSecurity` にCORS設定を適用

```java
@Configuration
@EnableWebSecurity
public class SecurityConfig {

    @Bean
    public SecurityFilterChain securityFilterChain(HttpSecurity http) throws Exception {
        http
            .cors(Customizer.withDefaults()) // CORSを有効化
            .authorizeHttpRequests(auth -> auth.anyRequest().authenticated())
            .formLogin()
            .and()
            .logout();
        return http.build();
    }
}
```

---

## 4. セキュリティヘッダーのカスタマイズ

Spring Security は、デフォルトで様々な**セキュリティヘッダー** を有効化しています。

### (1) セキュリティヘッダーのカスタマイズ

```java
@Configuration
@EnableWebSecurity
public class SecurityConfig {

    @Bean
    public SecurityFilterChain securityFilterChain(HttpSecurity http) throws Exception {
        http
            .headers(headers -> headers
                .contentSecurityPolicy("default-src 'self'") // Content Security Policy (CSP)
                .xssProtection(xss -> xss.block(true)) // XSS 対策
                .frameOptions(frame -> frame.deny()) // iframeの利用を禁止
            )
            .authorizeHttpRequests(auth -> auth.anyRequest().authenticated())
            .formLogin()
            .and()
            .logout();
        return http.build();
    }
}
```

### 設定のポイント
- `contentSecurityPolicy("default-src 'self'")`：外部スクリプトの実行を制限
- `xssProtection(xss -> xss.block(true))`：XSS対策を有効化
- `frameOptions(frame -> frame.deny())`：クリックジャッキング攻撃を防ぐため `iframe` を禁止

---

## 5. まとめ

- **セッション管理** → 同時ログイン制御やセッション固定攻撃の防止
- **Remember-Me認証** → ログイン状態を維持
- **CORS設定** → フロントエンドとバックエンド間の通信制御
- **セキュリティヘッダー** → XSS対策やクリックジャッキング防止

**📌 次のステップ**
- API セキュリティ（Rate Limiting、CSRF対策）
- WebSocket でのセキュリティ対策

---

# Spring Security - API セキュリティ & WebSocket セキュリティ対策

## 1. API セキュリティ対策

APIを安全に保つためには、**Rate Limiting**（リクエスト制限）や **CSRF 対策** が重要です。

### (1) Rate Limiting（リクエスト制限）

Spring Boot で **Rate Limiting** を実装するには、`Bucket4j` や `Spring Boot Resilience4j` などのライブラリを使用できます。

#### ① `Bucket4j` を利用したレート制限

**(1) 依存関係を追加**

```xml
<dependency>
    <groupId>com.github.vladimir-bukhtoyarov</groupId>
    <artifactId>bucket4j-core</artifactId>
    <version>8.0.0</version>
</dependency>
```

**(2) レート制限を適用するフィルターを作成**

```java
import io.github.bucket4j.Bandwidth;
import io.github.bucket4j.Bucket;
import io.github.bucket4j.Refill;
import org.springframework.stereotype.Component;

import javax.servlet.*;
import javax.servlet.http.HttpServletResponse;
import java.io.IOException;
import java.time.Duration;

@Component
public class RateLimitingFilter implements Filter {
    private final Bucket bucket;

    public RateLimitingFilter() {
        this.bucket = Bucket.builder()
                .addLimit(Bandwidth.classic(5, Refill.intervally(5, Duration.ofMinutes(1))))
                .build();
    }

    @Override
    public void doFilter(ServletRequest request, ServletResponse response, FilterChain chain) throws IOException, ServletException {
        if (bucket.tryConsume(1)) {
            chain.doFilter(request, response);
        } else {
            ((HttpServletResponse) response).sendError(HttpServletResponse.SC_TOO_MANY_REQUESTS, "Too many requests");
        }
    }
}
```

- **1分間に5回までのリクエストを許可**
- 超過すると `429 Too Many Requests` を返す

---

### (2) CSRF（クロスサイトリクエストフォージェリ）対策

Spring Security では、**CSRF保護** がデフォルトで有効になっています。API では通常 `stateless` 設定を使用するため、CSRFを無効化するケースもあります。

```java
@Configuration
@EnableWebSecurity
public class SecurityConfig {
    
    @Bean
    public SecurityFilterChain securityFilterChain(HttpSecurity http) throws Exception {
        http
            .csrf(csrf -> csrf.disable()) // APIの場合は無効化（トークン認証を使用するため）
            .authorizeHttpRequests(auth -> auth.anyRequest().authenticated())
            .formLogin()
            .and()
            .logout();
        return http.build();
    }
}
```

**💡 推奨**: CSRFトークンを活用する場合、`csrfTokenRepository()` を設定できます。

```java
http
    .csrf(csrf -> csrf
        .csrfTokenRepository(CookieCsrfTokenRepository.withHttpOnlyFalse()));
```

- CSRF トークンを **Cookie に保存** し、リクエスト時に送信

---

## 2. WebSocket のセキュリティ対策

WebSocket では、**認証・認可** の設定が重要です。

### (1) WebSocket セキュリティの有効化

```java
@Configuration
@EnableWebSecurity
public class WebSocketSecurityConfig {

    @Bean
    public SecurityFilterChain securityFilterChain(HttpSecurity http) throws Exception {
        http
            .authorizeHttpRequests(auth -> auth.anyRequest().authenticated())
            .csrf(csrf -> csrf.ignoringRequestMatchers("/ws/**")); // WebSocket の場合は CSRF 無効化
        return http.build();
    }
}
```

### (2) WebSocket ハンドラーの認証処理

```java
@Component
public class AuthenticatedWebSocketHandler extends TextWebSocketHandler {

    @Override
    public void afterConnectionEstablished(WebSocketSession session) throws Exception {
        Authentication authentication = (Authentication) session.getPrincipal();
        if (authentication == null || !authentication.isAuthenticated()) {
            session.close(CloseStatus.NOT_ACCEPTABLE);
        }
    }
}
```

### (3) WebSocket メッセージの認可

```java
@Configuration
@EnableWebSocketSecurity
public class WebSocketSecurityConfig {
    
    @Bean
    public SecurityFilterChain securityFilterChain(HttpSecurity http) throws Exception {
        http
            .authorizeHttpRequests(auth -> auth.requestMatchers("/ws/**").hasRole("USER"))
            .formLogin();
        return http.build();
    }
}
```

- **`/ws/**` の WebSocket エンドポイントに `ROLE_USER` を持つユーザーのみアクセス可能**

---

## 3. まとめ

- **Rate Limiting（レート制限）** → `Bucket4j` を利用してリクエスト制限
- **CSRF対策** → `CookieCsrfTokenRepository` を活用する or API の場合は無効化
- **WebSocket のセキュリティ** → 認証・認可の適用

**📌 次のステップ**
- OAuth2.0 + JWT を使った認証・認可
- クラウド環境での Spring Security のベストプラクティス


---

# Spring Security - クラウド環境でのベストプラクティス

## 1. クラウド環境における Spring Security の考慮点

クラウド環境では、セキュリティを強化するために以下のポイントが重要です。

| 項目 | 説明 |
|------|------------------------------------------------------------|
| **環境変数の活用** | 認証情報や秘密鍵を環境変数で管理する |
| **HTTPS の強制** | クラウドのリバースプロキシ経由で HTTPS を適用する |
| **OAuth2.0 & JWT** | クラウド環境での分散認証管理に適用する |
| **CORS の適切な設定** | フロントエンドとバックエンド間のセキュアな通信を確保 |
| **API Gateway の利用** | セキュリティポリシーを一元管理する |

---

## 2. 環境変数を活用した認証情報の管理

### (1) `application.yml` で環境変数を利用

```yaml
spring:
  security:
    oauth2:
      client:
        registration:
          google:
            client-id: ${GOOGLE_CLIENT_ID}
            client-secret: ${GOOGLE_CLIENT_SECRET}
```

**💡 ポイント:**
- `GOOGLE_CLIENT_ID` や `GOOGLE_CLIENT_SECRET` は環境変数で管理し、直接ハードコードしない。

---

## 3. HTTPS の強制

クラウド環境では、リバースプロキシ（Nginx, AWS ALB など）を使用し、HTTPS を適用する。

**(1) Spring Security で HTTP → HTTPS リダイレクトを適用**

```java
@Configuration
@EnableWebSecurity
public class SecurityConfig {
    @Bean
    public SecurityFilterChain securityFilterChain(HttpSecurity http) throws Exception {
        http
            .requiresChannel(channel -> channel.anyRequest().requiresSecure()) // HTTPS を強制
            .authorizeHttpRequests(auth -> auth.anyRequest().authenticated())
            .formLogin()
            .and()
            .logout();
        return http.build();
    }
}
```

---

## 4. API Gateway を活用した認証管理

クラウド環境では、API Gateway（AWS API Gateway, Azure API Management など）を利用することで、認証管理を一元化できます。

### (1) API Gateway で JWT 認証を適用

AWS API Gateway で JWT 認証を適用する例:
- Cognito や Auth0 を使用し、JWT を発行
- `Authorization` ヘッダーを API Gateway で検証

```yaml
securitySchemes:
  bearerAuth:
    type: http
    scheme: bearer
    bearerFormat: JWT
```

**💡 ポイント:**
- API Gateway で JWT の検証を行い、Spring Security 側での認証負荷を軽減。

---

## 5. CORS の適切な設定

クラウド環境では、CORS を適切に設定することで、セキュアな通信を確保できます。

```java
@Configuration
public class CorsConfig {
    @Bean
    public CorsFilter corsFilter() {
        UrlBasedCorsConfigurationSource source = new UrlBasedCorsConfigurationSource();
        CorsConfiguration config = new CorsConfiguration();
        config.setAllowedOrigins(List.of("https://frontend.example.com")); // 許可するオリジン
        config.setAllowedMethods(List.of("GET", "POST", "PUT", "DELETE"));
        config.setAllowedHeaders(List.of("Authorization", "Content-Type"));
        config.setAllowCredentials(true);
        source.registerCorsConfiguration("/**", config);
        return new CorsFilter(source);
    }
}
```

**💡 ポイント:**
- 許可するオリジンを制限し、オープンな CORS 設定を避ける。

---

## 6. まとめ

- **環境変数を活用** して認証情報を管理
- **HTTPS を強制** し、セキュアな通信を確保
- **API Gateway を活用** して認証負荷を軽減
- **CORS 設定を適切に** してフロントエンドと安全に接続

**📌 次のステップ**
- Kubernetes 環境での Spring Security の管理
- Serverless（AWS Lambda, Azure Functions）でのセキュリティ対策

---

# Spring Security - Kubernetes & Serverless 環境での管理

## 1. Kubernetes 環境での Spring Security の管理

Kubernetes で Spring Security を適用する際、以下のポイントに注意する必要があります。

| 項目 | 説明 |
|------|------------------------------------------------------------|
| **Secret 管理** | 環境変数や Kubernetes Secrets を活用する |
| **Ingress での HTTPS 強制** | Ingress Controller を活用し HTTPS を適用する |
| **OAuth2.0 & JWT** | 分散環境での認証・認可を実装する |
| **Pod 内のセキュリティ** | RBAC や Network Policy でアクセス制御を行う |

---

### (1) Kubernetes Secrets による認証情報の管理

Kubernetes では、`Secret` を利用して機密情報（API キー、JWT 秘密鍵など）を管理します。

#### ① Secret の作成

```sh
echo -n "my-secret-value" | base64
kubectl create secret generic my-secret --from-literal=jwt-secret=my-secret-value
```

#### ② Spring Boot で Secret を利用する

```yaml
spring:
  security:
    jwt:
      secret: ${JWT_SECRET}
```

#### ③ Deployment で環境変数として注入

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: spring-app
spec:
  template:
    spec:
      containers:
        - name: spring-app
          env:
            - name: JWT_SECRET
              valueFrom:
                secretKeyRef:
                  name: my-secret
                  key: jwt-secret
```

**💡 ポイント:**
- Kubernetes Secrets を利用し、環境変数として Spring Boot に注入。

---

### (2) Ingress で HTTPS を強制

```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: spring-ingress
  annotations:
    nginx.ingress.kubernetes.io/ssl-redirect: "true"
spec:
  rules:
    - host: example.com
      http:
        paths:
          - path: /
            pathType: Prefix
            backend:
              service:
                name: spring-app
                port:
                  number: 8080
```

**💡 ポイント:**
- Ingress Controller を使い、HTTPS リダイレクトを適用。

---

### (3) Kubernetes RBAC を利用したアクセス制御

```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: Role
metadata:
  name: app-role
rules:
  - apiGroups: [""]
    resources: ["pods", "services"]
    verbs: ["get", "list"]
```

**💡 ポイント:**
- RBAC（Role-Based Access Control）で Kubernetes リソースのアクセス制御を実施。

---

## 2. Serverless（AWS Lambda, Azure Functions）でのセキュリティ対策

Serverless 環境（AWS Lambda, Azure Functions）では、Spring Security を適用する際の考慮点が異なります。

### (1) AWS Lambda での JWT 認証

#### ① API Gateway の設定

AWS API Gateway で JWT 認証を適用する場合、Cognito や Auth0 を使用します。

```yaml
securitySchemes:
  bearerAuth:
    type: http
    scheme: bearer
    bearerFormat: JWT
```

**💡 ポイント:**
- API Gateway で JWT の検証を行い、Lambda での負荷を軽減。

#### ② Lambda の認証処理

```java
public class LambdaHandler {
    public APIGatewayProxyResponseEvent handleRequest(APIGatewayProxyRequestEvent event, Context context) {
        String token = event.getHeaders().get("Authorization");
        if (JwtUtil.validateToken(token)) {
            return new APIGatewayProxyResponseEvent().withStatusCode(200).withBody("認証成功");
        } else {
            return new APIGatewayProxyResponseEvent().withStatusCode(401).withBody("認証失敗");
        }
    }
}
```

---

### (2) Azure Functions でのセキュリティ対策

Azure Functions では、Managed Identity や Function Keys を活用してセキュリティを強化します。

#### ① Function の認証を Managed Identity に統合

```yaml
authLevel: function
identity:
  type: SystemAssigned
```

**💡 ポイント:**
- **Managed Identity** を利用し、Azure AD 認証を適用。

---

## 3. まとめ

- **Kubernetes では Secret, RBAC, Ingress を活用し、セキュリティを強化**
- **AWS Lambda では API Gateway + JWT を組み合わせて認証を実装**
- **Azure Functions では Managed Identity を活用し、アクセス管理を強化**

**📌 次のステップ**
- マイクロサービス環境における Spring Security の適用
- Istio / Service Mesh との統合によるセキュリティ強化

---

# Spring Security - マイクロサービス環境での適用 & Istio/Service Mesh との統合

## 1. マイクロサービス環境での Spring Security の適用

マイクロサービス環境では、各サービス間の認証・認可を適切に管理することが重要です。

| セキュリティ要件 | 方式 |
|------------------|------------------------------------------------|
| **サービス間認証** | OAuth2.0 + JWT を使用 |
| **API Gateway の活用** | 認証処理を API Gateway にオフロード |
| **RBAC（ロールベースアクセス制御）** | 各サービスごとにロールを適用 |
| **トランスポートレイヤーの保護** | HTTPS + mTLS（Istio など） |

---

### (1) 各サービスでの JWT 認証

マイクロサービスごとに JWT を検証し、認可を適用します。

#### ① ユーザーサービス（認証を担当）

```java
@RestController
@RequestMapping("/auth")
public class AuthController {
    @PostMapping("/token")
    public String generateToken(@RequestParam String username) {
        return JwtUtil.generateToken(username);
    }
}
```

#### ② 他のサービスで JWT を検証

```java
@Component
public class JwtAuthenticationFilter extends OncePerRequestFilter {
    @Override
    protected void doFilterInternal(HttpServletRequest request, HttpServletResponse response, FilterChain filterChain) 
            throws ServletException, IOException {
        String token = request.getHeader("Authorization");
        if (token != null && token.startsWith("Bearer ")) {
            token = token.substring(7);
            try {
                Jws<Claims> claims = JwtUtil.validateToken(token);
                String username = claims.getBody().getSubject();
                // 認証成功時の処理
            } catch (JwtException e) {
                response.sendError(HttpServletResponse.SC_UNAUTHORIZED);
                return;
            }
        }
        filterChain.doFilter(request, response);
    }
}
```

**💡 ポイント:**
- 認証は **ユーザーサービス** に集約し、他のサービスは **JWT を検証** するだけにする。

---

### (2) API Gateway の活用

API Gateway（Spring Cloud Gateway, Kong, AWS API Gateway など）を使用し、認証を一元化。

#### ① Spring Cloud Gateway で JWT 検証

```yaml
spring:
  cloud:
    gateway:
      routes:
        - id: user-service
          uri: http://user-service:8080
          predicates:
            - Path=/users/**
          filters:
            - AuthenticationFilter
```

**💡 ポイント:**
- **API Gateway で JWT の認証を行い、各マイクロサービスの負荷を軽減**

---

## 2. Istio / Service Mesh との統合によるセキュリティ強化

Service Mesh（Istio, Linkerd など）を活用し、サービス間の通信を保護。

### (1) Istio で mTLS（相互TLS）を有効化

Istio の `PeerAuthentication` を使い、mTLS を適用。

```yaml
apiVersion: security.istio.io/v1beta1
kind: PeerAuthentication
metadata:
  name: default
  namespace: default
spec:
  mtls:
    mode: STRICT
```

**💡 ポイント:**
- **mTLS を適用し、サービス間通信を暗号化**

---

### (2) Istio で JWT 認証を適用

Istio では、JWT の検証を **Envoy Proxy** で実施可能。

```yaml
apiVersion: security.istio.io/v1beta1
kind: RequestAuthentication
metadata:
  name: jwt-auth
  namespace: default
spec:
  selector:
    matchLabels:
      app: user-service
  jwtRules:
    - issuer: "https://auth.example.com"
      jwksUri: "https://auth.example.com/.well-known/jwks.json"
```

**💡 ポイント:**
- **各マイクロサービスの JWT 検証を Istio にオフロード**

---

## 3. まとめ

- **マイクロサービス環境では OAuth2.0 + JWT を活用**
- **API Gateway で認証を一元化し、各サービスの負荷を軽減**
- **Istio を活用し、mTLS + JWT 認証を適用**

**📌 次のステップ**
- Zero Trust Architecture（ゼロトラスト）の実装
- セキュリティ監視とログ管理のベストプラクティス

---


# Spring Security - Zero Trust Architecture（ゼロトラスト） & セキュリティ監視・ログ管理

## 1. Zero Trust Architecture（ゼロトラスト）の実装

ゼロトラストアーキテクチャ（Zero Trust Architecture, ZTA）は、「信頼しない、常に検証する」という原則に基づき、ネットワークの内外を問わず、すべてのリクエストを検証するセキュリティモデルです。

### (1) Zero Trust の基本原則

| 原則 | 説明 |
|------|------------------------------------------------|
| **最小権限の原則（Least Privilege）** | 必要最小限の権限のみを付与する |
| **継続的な認証・検証（Continuous Authentication）** | ユーザーやデバイスの認証を継続的に実施 |
| **マイクロセグメンテーション** | ネットワークを細かく分割し、サービスごとにアクセス制御 |
| **暗号化の徹底** | 通信・データをすべて暗号化 |
| **リアルタイムの監視とログ管理** | すべてのアクティビティを記録し、異常検知を行う |

---

### (2) Spring Security における Zero Trust の適用

#### ① ユーザー認証を強化（多要素認証 MFA）

```java
@Configuration
@EnableWebSecurity
public class SecurityConfig {
    
    @Bean
    public SecurityFilterChain securityFilterChain(HttpSecurity http) throws Exception {
        http
            .authorizeHttpRequests(auth -> auth.anyRequest().authenticated())
            .formLogin()
            .and()
            .sessionManagement(session -> session.sessionFixation().migrateSession())
            .logout();
        return http.build();
    }
}
```

- **MFA（多要素認証）を適用** し、認証の強度を向上。
- **セッション固定攻撃対策（Session Fixation Protection）を適用**

#### ② サービス間の認証を強化（mTLS + JWT）

```yaml
apiVersion: security.istio.io/v1beta1
kind: PeerAuthentication
metadata:
  name: strict-mtls
  namespace: default
spec:
  mtls:
    mode: STRICT
```

- **mTLS を適用し、サービス間の通信を暗号化**

#### ③ RBAC（ロールベースアクセス制御）を適用

```java
@Configuration
@EnableMethodSecurity
public class MethodSecurityConfig {
    
    @PreAuthorize("hasRole('ADMIN')")
    public void adminOnlyAction() {
        // 管理者専用のアクション
    }
}
```

- **ユーザーのロールに基づいた認可を適用**

---

## 2. セキュリティ監視とログ管理のベストプラクティス

セキュリティを強化するためには、ログ管理と異常検知が不可欠です。

### (1) 監視対象

| 監視ポイント | 説明 |
|-------------|------------------------------------------------|
| **認証ログ** | ログイン・ログアウトの成功・失敗記録 |
| **API アクセスログ** | 誰が・いつ・どのエンドポイントを利用したか |
| **異常検知** | 短時間に多数のログイン失敗が発生した場合のアラート |
| **監査ログ** | 重要な管理操作の記録（ユーザー作成・権限変更など） |

---

### (2) Spring Security で監視ログを記録

#### ① 認証ログの出力

```java
@Component
public class AuthenticationLogger implements ApplicationListener<AuthenticationSuccessEvent> {
    private static final Logger logger = LoggerFactory.getLogger(AuthenticationLogger.class);

    @Override
    public void onApplicationEvent(AuthenticationSuccessEvent event) {
        logger.info("User {} logged in successfully", event.getAuthentication().getName());
    }
}
```

#### ② 失敗したログイン試行の記録

```java
@Component
public class AuthenticationFailureLogger implements ApplicationListener<AuthenticationFailureBadCredentialsEvent> {
    private static final Logger logger = LoggerFactory.getLogger(AuthenticationFailureLogger.class);

    @Override
    public void onApplicationEvent(AuthenticationFailureBadCredentialsEvent event) {
        logger.warn("Failed login attempt for user: {}", event.getAuthentication().getName());
    }
}
```

- **成功・失敗のログインイベントを記録し、不正アクセスを監視**

---

### (3) 監視ツールとの統合

| ツール | 説明 |
|--------|------------------------------------------------------------|
| **ELK Stack (Elasticsearch, Logstash, Kibana)** | ログの収集・分析・可視化 |
| **Prometheus + Grafana** | メトリクス監視とアラート設定 |
| **AWS CloudWatch / Azure Monitor** | クラウド環境でのログ監視 |
| **SIEM（Security Information and Event Management）** | セキュリティイベントの統合監視 |

#### ① ELK Stack でログを収集

```yaml
output {
  elasticsearch {
    hosts => ["http://elasticsearch:9200"]
    index => "spring-security-logs"
  }
}
```

- **Logstash を使い、Spring Security のログを Elasticsearch に転送**

#### ② Prometheus + Grafana で監視

```yaml
scrape_configs:
  - job_name: 'spring-app'
    metrics_path: '/actuator/prometheus'
    static_configs:
      - targets: ['spring-app:8080']
```

- **Spring Boot Actuator と連携し、メトリクスを可視化**

---

## 3. まとめ

- **Zero Trust Architecture（ゼロトラスト）を適用し、認証・認可を強化**
- **ログ管理と監視ツールを組み合わせ、異常検知を自動化**
- **ELK / Prometheus / SIEM などのツールを活用し、セキュリティを可視化**

**📌 次のステップ**
- AI を活用したセキュリティ異常検知
- 脅威インテリジェンス（Threat Intelligence）との連携

---

# Spring Security - AI を活用したセキュリティ異常検知 & 脅威インテリジェンスとの連携

## 1. AI を活用したセキュリティ異常検知

AI を活用した異常検知（Anomaly Detection）は、セキュリティの脅威を自動的に分析し、リアルタイムでアラートを発する仕組みです。

### (1) AI を活用した異常検知の主な手法

| 手法 | 説明 |
|------|------------------------------------------------------------|
| **機械学習（ML）ベースのログ分析** | ユーザー行動のパターンを学習し、不審なアクティビティを検出 |
| **リアルタイム異常検知（Streaming Analytics）** | Kafka や Flink を活用し、リアルタイムでログ分析 |
| **自動インシデント対応（SOAR）** | AI を活用し、異常が発生した際に自動的に対策を実行 |

---

### (2) Spring Security ログを AI モデルで分析

#### ① ELK Stack + ML でログを解析

```yaml
output {
  elasticsearch {
    hosts => ["http://elasticsearch:9200"]
    index => "security-logs"
  }
}
```

- **Elasticsearch にログを保存し、Kibana の Machine Learning モジュールで分析**

#### ② Python で異常検知（例: ログイン試行回数の異常検出）

```python
import pandas as pd
from sklearn.ensemble import IsolationForest

# ログデータをロード
log_data = pd.read_csv("security_logs.csv")

# 特徴量の選択（例：ログイン試行回数）
X = log_data[["failed_login_attempts", "login_time"]]

# Isolation Forest で異常検知
model = IsolationForest(contamination=0.05)
log_data["anomaly"] = model.fit_predict(X)

# 異常が検出されたログを表示
print(log_data[log_data["anomaly"] == -1])
```

- **Isolation Forest を活用し、異常なログイン試行を検出**
- **異常が検出された場合、アラートを発生**

---

## 2. 脅威インテリジェンス（Threat Intelligence）との連携

脅威インテリジェンスとは、最新のセキュリティ脅威情報（IP、ドメイン、マルウェアシグネチャなど）を活用し、リアルタイムで攻撃を防御する仕組みです。

### (1) 脅威インテリジェンスの主な活用方法

| 方法 | 説明 |
|------|------------------------------------------------------------|
| **既知の悪意のある IP / ドメインのブロック** | Threat Intelligence フィードを活用し、攻撃元をブロック |
| **YARA ルールによるマルウェア検知** | マルウェアのパターンを定義し、ファイルスキャンを実施 |
| **SIEM（Security Information and Event Management）連携** | SIEM を活用し、脅威をリアルタイム分析 |

---

### (2) Spring Security で脅威インテリジェンスを適用

#### ① 既知の悪意のある IP をブロック

```java
@Component
public class IpBlacklistFilter extends OncePerRequestFilter {
    private static final Set<String> BLACKLISTED_IPS = Set.of("192.168.1.100", "203.0.113.45");

    @Override
    protected void doFilterInternal(HttpServletRequest request, HttpServletResponse response, FilterChain filterChain)
            throws ServletException, IOException {
        String ipAddress = request.getRemoteAddr();
        if (BLACKLISTED_IPS.contains(ipAddress)) {
            response.sendError(HttpServletResponse.SC_FORBIDDEN, "Access Denied");
            return;
        }
        filterChain.doFilter(request, response);
    }
}
```

- **ブラックリストに登録された IP からのアクセスを拒否**

#### ② Threat Intelligence API を活用（例: IBM X-Force Exchange）

```python
import requests

API_KEY = "your_api_key"
IP_ADDRESS = "203.0.113.45"

response = requests.get(
    f"https://api.xforce.ibmcloud.com/ipr/{IP_ADDRESS}",
    headers={"Authorization": f"Bearer {API_KEY}"}
)

if response.json().get("score", 0) > 5:
    print("High risk IP detected! Blocking request.")
```

- **IBM X-Force Exchange などの脅威インテリジェンス API を活用し、リスクの高い IP をブロック**

---

## 3. まとめ

- **AI を活用してセキュリティログを分析し、異常を検知**
- **機械学習モデルを利用して、不審なログインや API アクセスを識別**
- **脅威インテリジェンスを活用し、既知の悪意のある IP やマルウェアをブロック**

**📌 次のステップ**
- DevSecOps における Spring Security の適用
- セキュアな CI/CD パイプラインの構築

---

# Spring Security - DevSecOps における適用 & セキュアな CI/CD パイプラインの構築

## 1. DevSecOps における Spring Security の適用

DevSecOps（Development, Security, Operations）は、開発プロセスにセキュリティを統合するアプローチです。

| 項目 | 説明 |
|------|------------------------------------------------|
| **シフトレフト（Shift Left）** | 開発の早い段階でセキュリティを適用 |
| **自動化テスト** | セキュリティテスト（SAST, DAST, SCA）を CI/CD に組み込む |
| **コンテナセキュリティ** | Docker イメージの脆弱性スキャンを実施 |
| **ゼロトラスト** | 認証・認可を常に検証し、信頼せず監視 |

---

### (1) セキュリティテストの自動化

#### ① 静的解析（SAST: Static Application Security Testing）

```yaml
name: SAST Scan
on:
  push:
    branches:
      - main
jobs:
  sast:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout Repository
        uses: actions/checkout@v3
      - name: Run SonarQube Scan
        uses: sonarsource/sonarqube-scan-action@v1.0.1
        env:
          SONAR_TOKEN: ${{ secrets.SONAR_TOKEN }}
```

- **SonarQube を利用して、コードの静的解析を自動化**

#### ② 動的解析（DAST: Dynamic Application Security Testing）

```yaml
name: DAST Scan
on:
  push:
    branches:
      - main
jobs:
  dast:
    runs-on: ubuntu-latest
    steps:
      - name: Run OWASP ZAP Scan
        uses: zaproxy/action-full-scan@v0.4.0
        with:
          target: "https://example.com"
```

- **OWASP ZAP を利用して、アプリケーションの脆弱性を動的に検査**

#### ③ 依存関係スキャン（SCA: Software Composition Analysis）

```yaml
name: Dependency Scan
on:
  push:
    branches:
      - main
jobs:
  dependency_scan:
    runs-on: ubuntu-latest
    steps:
      - name: Run Snyk Scan
        uses: snyk/actions/maven@master
        env:
          SNYK_TOKEN: ${{ secrets.SNYK_TOKEN }}
```

- **Snyk を使用して、依存ライブラリの脆弱性をスキャン**

---

## 2. セキュアな CI/CD パイプラインの構築

### (1) CI/CD パイプラインにセキュリティを組み込む

| ステージ | セキュリティ対策 |
|----------|---------------------------------|
| **コードコミット** | SAST（静的解析）を実施 |
| **ビルド** | 依存関係の脆弱性スキャン（SCA） |
| **デプロイ前** | DAST（動的解析）を実施 |
| **デプロイ後** | ログ監視とアラート通知 |

#### ① CI/CD でのセキュリティチェック例

```yaml
name: Secure CI/CD Pipeline
on:
  push:
    branches:
      - main
jobs:
  security_checks:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout Repository
        uses: actions/checkout@v3
      - name: Run SAST Scan
        uses: sonarsource/sonarqube-scan-action@v1.0.1
        env:
          SONAR_TOKEN: ${{ secrets.SONAR_TOKEN }}
      - name: Run Dependency Scan
        uses: snyk/actions/maven@master
        env:
          SNYK_TOKEN: ${{ secrets.SNYK_TOKEN }}
      - name: Run DAST Scan
        uses: zaproxy/action-full-scan@v0.4.0
        with:
          target: "https://example.com"
```

---

### (2) コンテナセキュリティの強化

#### ① Docker イメージの脆弱性スキャン

```yaml
name: Container Security Scan
on:
  push:
    branches:
      - main
jobs:
  scan:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout Repository
        uses: actions/checkout@v3
      - name: Scan Docker Image
        uses: aquasecurity/trivy-action@master
        with:
          image-ref: "my-app:latest"
```

- **Trivy を使って Docker イメージの脆弱性をスキャン**

#### ② コンテナのランタイムセキュリティ（Falco）

```yaml
apiVersion: apps/v1
kind: DaemonSet
metadata:
  name: falco
spec:
  template:
    spec:
      containers:
        - name: falco
          image: falcosecurity/falco
          securityContext:
            privileged: true
```

- **Falco を活用し、コンテナのリアルタイム監視を実施**

---

## 3. まとめ

- **DevSecOps では、SAST, DAST, SCA を組み合わせ、開発の早い段階でセキュリティを適用**
- **CI/CD パイプラインにセキュリティチェックを統合し、自動化**
- **コンテナ環境では、Trivy や Falco で脆弱性スキャンとランタイム監視を実施**

**📌 次のステップ**
- クラウドネイティブセキュリティのベストプラクティス
- AI を活用した DevSecOps の最適化

coming soon
