<html>
<body>
<!--StartFragment--><html><head></head><body><h1>JPA（Java Persistence API）開発について</h1>
<h2>1. JPAとは？（初学者向け）</h2>
<h3>JPAの概要</h3>
<p>JPA（Java Persistence API）は、Javaアプリケーションでデータベースを扱うための仕様です。ORM（Object-Relational Mapping）技術を用いて、Javaのオブジェクトとデータベースのレコードをマッピングします。</p>
<h3>主な特徴</h3>

特徴 | 説明
-- | --
ORMを採用 | Javaオブジェクトとデータベーステーブルのマッピングが可能
標準API | JPAはJava EEの標準仕様であり、HibernateやEclipseLinkなどの実装がある
SQLを意識しない | エンティティを利用して、SQLの記述なしでデータ操作が可能


<h3>3.2 関連のマッピング</h3>
<h4>【例】OneToMany</h4>
<pre><code class="language-java">@Entity
public class Department {
    @Id @GeneratedValue
    private Long id;
    
    @OneToMany(mappedBy = "department")
    private List&lt;Employee&gt; employees;
}
</code></pre>
<pre><code class="language-java">@Entity
public class Employee {
    @Id @GeneratedValue
    private Long id;
    
    @ManyToOne
    @JoinColumn(name = "department_id")
    private Department department;
}
</code></pre>
<h3>3.3 JPQLとネイティブクエリ</h3>
<h4>【例】JPQLを使ったクエリ</h4>
<pre><code class="language-java">@Query("SELECT u FROM User u WHERE u.name = :name")
List&lt;User&gt; findByName(@Param("name") String name);
</code></pre>
<h4>【例】ネイティブクエリ</h4>
<pre><code class="language-java">@Query(value = "SELECT * FROM users WHERE email = ?1", nativeQuery = true)
User findByEmail(String email);
</code></pre>
<h3>3.4 トランザクション管理</h3>
<pre><code class="language-java">@Transactional
public void updateUser(Long id, String name) {
    User user = userRepository.findById(id).orElseThrow();
    user.setName(name);
    userRepository.save(user);
}
</code></pre>
<h2>4. まとめ</h2>
<p>JPAを利用すると、データベース操作を簡潔に記述でき、ORMを活用することで保守性の高いコードを実装できます。Spring Bootと組み合わせることで、より効率的な開発が可能になります。</p></body></html><!--EndFragment-->
</body>
</html>