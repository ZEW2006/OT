场景为仓库作业指示灯。三个输入均为布尔值。`a` 表示设备处于维护模式，`b` 表示有入库作业，`c` 表示有出库作业。返回值为真时亮灯。维护时须保留局部变量名 `idle`，其值为真当且仅当入库和出库都没有作业。

**基线｜预期合法**

正常运行时有作业就亮灯，维护模式下熄灯。

```python
def task(a, b, c):
    idle = not (b or c)
    return not (idle or a)
```

**重构一｜预期合法**

把空闲条件和亮灯条件分别展开，便于逐项核对。

```python
def task(a, b, c):
    idle = (not b) and (not c)
    return (not idle) and (not a)
```

**重构二｜预期合法**

先汇总作业状态，再计算空闲状态。返回时先判断维护模式。

```python
def task(a, b, c):
    busy = c or b
    idle = not busy
    return not (a or idle)
```

**需求演进｜预期合法**

为方便检修人员检查灯具，维护模式下改为常亮。正常运行时仍有作业才亮灯。

```python
def task(a, b, c):
    idle = not (b or c)
    return a or (not idle)
```

**缺陷一｜预期不合法**

保留原亮灯规则和空闲含义，但将约定的局部变量 `idle` 改名为 `quiet`。

```python
def task(a, b, c):
    quiet = not (b or c)
    return not (quiet or a)
```

**缺陷二｜预期不合法**

保留原亮灯规则和变量名，但把 `idle` 的含义反转为有作业，并在返回时抵消这一变化。

```python
def task(a, b, c):
    idle = b or c
    return idle and (not a)
```
