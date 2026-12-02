# D8 调试记录

## 业务预期
- 两次未传 history 的调用，最终历史长度应为：1 1
- [5, 2, 8] 的平均值应为：5.0
- 预算 2000、支出 5 + 2 后，余额应为：1993

## Bug 1：循环边界
- 原始异常：IndexError: list index out of range
- 断点位置：原始文件第 4 行，total += amounts[i]
- 我看到的 i 与 len(amounts)：i 依次为 0、1、2、3，列表长度始终为 3
- 我排除的猜测：输入列表本身错误；实际 amounts 为 [5, 2, 8]
- 修改内容：range(len(amounts) + 1) 改为 range(len(amounts))
- 修后出现的新现象：平均值输出 5.0，随后暴露 KeyError: 'budjet'

## Bug 2：字典键名
- 原始异常：KeyError: 'budjet'
- 字典真正拥有的键：budget 和 total
- 程序错误索取的键：budjet
- 修改内容：record["budjet"] 改为 record["budget"]
- 修后仍不正确的业务结果：history length: 2 2

## Bug 3：共享默认列表
- 不报错但错误的现象：两次独立添加后，历史长度为 2 2，而不是 1 1
- 断点位置：当时的第 16 行，打印历史长度之前
- h1 的内容：[('coffee', 5), ('mrt', 2)]
- h2 的内容：[('coffee', 5), ('mrt', 2)]
- h1 is h2 的结果：True，证明二者引用同一个列表
- 我排除的猜测：两个独立列表碰巧内容相同
- 修改内容：默认参数改为 history=None；当 history is None 时，在本次调用中新建 []
- 最终回归输出：history length: 1 1；5.0；1993

## logging
- WARNING 等级下显示了：WARNING 和 ERROR 两条日志
- 改成 DEBUG 后多了：DEBUG: total = 15 和 INFO: calculation finished
- 两次 average 均为 5.0，说明日志等级不改变业务计算
- logging.error 只记录错误日志，不会自动中止后续 print

## 今天仍未掌握的地方
- 还不能独立选择断点位置；pdb 的 n 和 s 尚未实际练习