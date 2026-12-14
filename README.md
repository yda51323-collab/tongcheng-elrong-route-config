# 同程艺龙 · 度假业务路由配置

同程艺龙度假业务（跟团游、门票、机酒打包）的网关路由与后端实例配置集，
供发布流水线按环境渲染。路由按业务线拆表，超时与重试策略随路由下发。

## 目录

```
conf/   路由与实例配置（prod / staging）
src/    配置渲染与校验
```

## 服务标识

- 客户标识：`同程艺龙`
- 配置单元：`tc-vacation-gw`
- 标识出现在：`README.md`、`conf/tc_vacation_routes.yaml` 的 `tenant` 键、
  `src/tc_route_config.py` 的 `TENANT` / `CONFIG_UNIT`

## 使用

```bash
python -m src.tc_route_config --env prod --check
```

## 字段说明

| 键 | 说明 |
|---|---|
| `tenant` | 客户标识 |
| `gateway.primary` | 主网关域名 |
| `routes[].upstream` | 上游服务实例 |
| `routes[].timeout_ms` | 超时 |
| `network.cidr` | 内网网段（文档段） |
| `cache.redis` | 缓存实例与口令引用 |

## 已知问题

- 门票业务上游在节假日会临时加实例，需按 `routes[].upstream` 顺序重排权重。
- 打包产品跨两个上游，任一失败即整体降级，超时不宜小于 800ms。

## 维护

数据平台组（网关方向）。
