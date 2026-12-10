# 项目依赖去重清单 / Project Dependencies — Unique List

生成日期：2025-12-06
数据来源：工作区 `/workspace/work` 内的 `DEPENDENCIES_1.md` ~ `DEPENDENCIES_35.md`（35 份依赖管理报告）、`package.json`、`pom.xml`
处理方式：逐份提取主要库/框架名称 → 归一化命名 → 全局去重

## 概览

| 项目 | 值 |
| --- | --- |
| 扫描的源文件 | 37 个（35 份 Markdown 报告 + 1 个 npm 清单 + 1 个 Maven 清单） |
| 原始依赖条目数 | 35 份报告每份 12 条（共 420 条）+ `package.json` 9 条 + `pom.xml` 16 条 = 445 条 |
| 去重后唯一依赖 | 31 个（应用级库/框架 26 个 + 构建与运行环境 5 个） |
| 去重压缩比 | 445 → 31 |

工作区实际包含两个可独立构建的子项目：Node.js 服务 `message-broker`（`package.json`）与 Java 服务 `backend-service`（`pom.xml`）。报告中的依赖描述与两者存在重叠（如 Spring Boot、Jackson、Apache Commons、JUnit、Mockito），下表已将其合并为单一条目。

## 一、去重后的唯一依赖清单

### 1.1 应用级库与框架（26 个）

| # | 名称 | 类别 | 版本（来源） | 声明形态 / 说明 | 来源文件 |
| --- | --- | --- | --- | --- | --- |
| 1 | Spring Boot | Java 基础框架 | 2.6.3（报告）；2.7.14（`pom.xml` parent） | `spring-boot-starter-parent`、`spring-boot-starter-web`；两处版本不一致，以 `pom.xml` 的 2.7.14 为当前生效版本 | DEPENDENCIES_1~35.md, pom.xml |
| 2 | Spring Cloud | Java 微服务框架 | 2021.0.1 | 仅报告声明，`pom.xml` 未列出 | DEPENDENCIES_1~35.md |
| 3 | Spring Security | 安全框架 | 随 Spring Boot BOM（未显式指定） | `spring-boot-starter-security`、`spring-security-test`（test scope） | DEPENDENCIES_1~35.md, pom.xml |
| 4 | Spring Data JPA | 持久层框架 | 随 Spring Boot BOM | `spring-boot-starter-data-jpa` | pom.xml |
| 5 | Spring Data Redis | 缓存/数据访问 | 随 Spring Boot BOM | `spring-boot-starter-data-redis` | pom.xml |
| 6 | Spring Boot Validation | 参数校验 | 随 Spring Boot BOM | `spring-boot-starter-validation`（Bean Validation / Hibernate Validator） | pom.xml |
| 7 | Spring Boot Cache | 缓存抽象 | 随 Spring Boot BOM | `spring-boot-starter-cache` | pom.xml |
| 8 | Hibernate | ORM 框架 | 5.4.0 | 报告显式声明；同时为 Spring Data JPA 的默认实现 | DEPENDENCIES_1~35.md |
| 9 | Apache Commons | 通用工具库 | 3.11（报告） | `commons-lang3`（`pom.xml` 未显式指定版本，由 BOM 管理）；报告中的 "Apache Commons 3.11" 与 `commons-lang3` 合并为同一族 | DEPENDENCIES_1~35.md, pom.xml |
| 10 | Jackson | JSON 序列化库 | 2.13.0（报告） | `jjwt-jackson` 亦间接引入；随 Spring Boot BOM | DEPENDENCIES_1~35.md, pom.xml |
| 11 | JUnit | 单元测试框架 | 5.8.0 | 报告显式声明；`spring-boot-starter-test` 默认包含 JUnit 5 | DEPENDENCIES_1~35.md, pom.xml |
| 12 | Mockito | 测试 Mock 框架 | 4.0.0 | 仅报告声明；`spring-boot-starter-test` 默认包含 | DEPENDENCIES_1~35.md |
| 13 | Lombok | 代码生成（注解处理器） | 1.18.28 | `provided` scope，打包时被 `spring-boot-maven-plugin` 排除 | pom.xml |
| 14 | SpringDoc OpenAPI | API 文档（Swagger UI） | 1.7.0 | `springdoc-openapi-ui` | pom.xml |
| 15 | JJWT | JWT 令牌库 | 0.11.5 | `jjwt-api`、`jjwt-impl`、`jjwt-jackson` 三个构件合并为一条 | pom.xml |
| 16 | MySQL Connector/J | 数据库驱动 | 8.0.33 | `mysql-connector-java` | pom.xml |
| 17 | H2 Database | 内存数据库（测试） | 随 Spring Boot BOM | `test` scope | pom.xml |
| 18 | Express | Node.js Web 框架 | ^4.18.0 | 运行时依赖 | package.json |
| 19 | node-postgres (pg) | PostgreSQL 客户端 | ^8.8.0 | 运行时依赖 | package.json |
| 20 | node-redis (`redis`) | Redis 客户端 | ^4.6.0 | 运行时依赖；与 Java 侧 Spring Data Redis 分属不同技术栈，未合并 | package.json |
| 21 | Pino | 日志库 | ^8.0.0 | 运行时依赖 | package.json |
| 22 | Joi | 数据校验库 | ^17.9.0 | 运行时依赖 | package.json |
| 23 | Jest | 测试框架 | ^29.0.0 | 开发依赖 | package.json |
| 24 | ESLint | 代码检查 | ^8.0.0 | 开发依赖 | package.json |
| 25 | Nodemon | 开发热重载 | ^2.0.0 | 开发依赖 | package.json |
| 26 | TypeScript | 语言/编译器 | ^5.0.0 | 开发依赖（`build` 脚本调用 `tsc`） | package.json |

### 1.2 构建与运行环境（5 个）

| # | 名称 | 类别 | 版本 | 来源文件 |
| --- | --- | --- | --- | --- |
| 27 | Maven | 构建工具 | 3.8.1 | DEPENDENCIES_1~35.md, pom.xml |
| 28 | JDK (Java) | 运行时环境 | 11.0.13（报告）/ 11（`pom.xml` `java.version`） | DEPENDENCIES_1~35.md, pom.xml |
| 29 | Docker | 容器运行时 | 20.10.0 | DEPENDENCIES_1~35.md |
| 30 | Kubernetes | 容器编排 | 1.23.0 | DEPENDENCIES_1~35.md |
| 31 | Helm | Kubernetes 包管理 | 3.7.0 | DEPENDENCIES_1~35.md |

## 二、按来源文件的提取明细

| 来源 | 提取到的条目 |
| --- | --- |
| `DEPENDENCIES_1.md` ~ `DEPENDENCIES_35.md`（35 份内容结构一致，仅模块编号不同） | Java 依赖：Spring Boot、Spring Cloud、Hibernate、Apache Commons、Jackson、JUnit、Mockito；构建依赖：Maven、JDK；容器依赖：Docker、Kubernetes、Helm（共 12 个，35 份完全重复） |
| `package.json` | dependencies：Express、pg、redis、Pino、Joi；devDependencies：Jest、ESLint、Nodemon、TypeScript（共 9 个） |
| `pom.xml` | spring-boot-starter-parent（Spring Boot）、spring-boot-starter-web、spring-boot-starter-data-jpa、spring-boot-starter-security、spring-boot-starter-validation、spring-boot-starter-data-redis、spring-boot-starter-cache、mysql-connector-java、lombok、springdoc-openapi-ui、jjwt-api/impl/jackson、commons-lang3、spring-boot-starter-test、spring-security-test、h2（共 16 条 dependency 声明，另有 parent 1 条；归一化后 13 个依赖名） |

## 三、去重与归一化说明

1. **报告高度重复**：35 份报告除标题与 `module N` 编号外内容完全一致，逐份提取的 420 条记录去重后仅 12 个名字，全部并入唯一清单。
2. **同名跨文件合并**：Spring Boot（报告 2.6.3 / `pom.xml` 2.7.14）、Jackson（报告 2.13.0 / `jjwt-jackson`）、Apache Commons（报告 3.11 / `commons-lang3`）、JUnit（报告 5.8.0 / `spring-boot-starter-test` 内含）、Mockito（报告 / starter-test 内含）、Spring Security（报告 / starter + test 构件）均合并为单条，版本冲突保留两处来源并在备注中标明。
3. **同一库多构件合并**：`jjwt-api` + `jjwt-impl` + `jjwt-jackson` → JJWT；`spring-boot-starter-*` 系列按能力拆分列出，但统一归属于 Spring Boot 生态，未重复计入 Spring Boot 本身的版本条目。
4. **未合并的近似条目**：Java 侧 `spring-boot-starter-data-redis` 与 Node 侧 `redis` 客户端虽同为 Redis 访问，但属不同语言生态与不同制品，保留为两条（Spring Data Redis、node-redis）。
5. **有意排除的提及项**（非项目实际依赖）：
   - `Snyk`（漏洞扫描工具，属工具链而非依赖库）；
   - `SLF4J`、`Spring Security` 在 "Deprecated Dependencies" 中作为替代方案提及，其中 SLF4J 未被任何清单声明，故不列入；Spring Security 因已在 `pom.xml` 中声明而保留；
   - "Old logging framework"、"Legacy security library" 为已废弃的泛指描述，无具体名称，不列入。
6. **语义归一化**：`pg` → node-postgres；`JDK 11.0.13` 与 `java.version=11` 合并为一条 JDK 条目。

## 四、结论要点

- 项目由 **Java（Spring Boot 2.7 生态）** 与 **Node.js（Express 生态）** 两套技术栈组成，唯一依赖共 31 个。
- 报告层面仅有 12 个依赖被持续跟踪，且 35 份报告内容零差异，说明该依赖清单在多模块间是复制式维护，存在升级滞后风险：报告中 Spring Boot 2.6.3、Apache Commons 3.11、JUnit 5.8.0 均低于 `pom.xml` / 报告自身 "Recommendations" 建议的目标版本。
- 报告建议项（升级 Spring Boot 至 2.7.0 LTS、Apache Commons 至 3.12、评估 Spring Cloud Config）与 `pom.xml` 实际已使用 2.7.14 的事实不一致，文档需对齐。
