# D7：Git 快照、分支与冲突解决

## 1. 三种状态与 save / add / commit / push

- 工作区（working tree）：我在编辑器中修改，并通过 Ctrl+S 保存的实际文件。
- 暂存区（staging area）：git add 后，准备进入下一次 commit 的内容。
- 已提交历史：git commit 形成的本地提交快照和提交链。
- 保存文件（Ctrl+S）：只保存工作区文件，不会暂存或提交。
- git add：把当前保存的版本放入暂存区，不会生成新 commit。
- git commit：把暂存区内容写入本地历史并生成新 commit，但不会自动上传。
- git push：把本地提交上传到 GitHub，远程仓库这时才会更新。

## 2. HEAD 与分支

- HEAD 表示什么：当前所在位置；正常在分支上时，HEAD 指向当前分支。
- 分支表示什么：指向某个 commit 的可移动标签，不是项目文件夹的副本。
- git switch main 后：HEAD 改为指向 main，工作区显示 main 所指向 commit 的快照；其他分支保持不动。
- 创建分支是否等于复制整个项目文件夹：不是。创建分支只是增加一个指向现有 commit 的标签；git switch -c 还会把 HEAD 移到新分支。

## 3. 两次功能提交及真实哈希

- 第一次提交：6caa3b6，把 review_rule 从 manual 改为 dual_check。
- 第二次提交：56e5d43，把 audit_trail 从 optional 改为 required。
- 两次提交的关系：第二次通过父提交 6caa3b6 继承了 dual_check，不需要把第一次修改重复作为新差异提交。commit 是完整快照，diff 则显示相对父提交的新变化。

## 4. Fast-forward

- main 合并 feature-audit 是 Fast-forward；后来 main 合并 review-sgd 也是 Fast-forward。
- 合并 feature-audit 前，main 指向 c11f325；合并后指向 56e5d43，与 feature-audit 相同。
- 没有产生 merge commit，因为 main 原来的提交是 feature-audit 最新提交的祖先，历史没有分叉，只需向前移动 main 指针。
- Fast-forward 不等于 push。Fast-forward 只改变本地分支位置，push 才会上传提交到 GitHub。

## 5. 冲突双方、最终选择与标记清理

- 共同祖先 56e5d43 中的规则：review_rule 为 dual_check。
- HEAD / main 一侧：4fb48f0，把规则改为 sgd_owner，由账户负责人审核。
- review-risk 一侧：ec702a3，把规则改为 risk_team，由风险团队审核。
- 最终选择：merge commit 13a4232 使用 owner_plus_risk，表示账户负责人和风险团队共同审核；audit_trail 继续保留 required。
- 冲突标记：`<<<<<<< HEAD` 开始当前分支一侧；`=======` 分隔两侧；`>>>>>>> review-risk` 标记传入分支一侧并结束冲突区域。
- 固定步骤：看懂双方内容 → 写出最终业务结果 → 删除冲突标记和重复行 → git add 标记已解决 → git commit 完成合并。

## 6. 安全边界

- 本地 commit 后，GitHub 不会立即更新；只有 push 后才上传。
- git merge --abort 只能用于退出尚未完成 merge commit 的本次合并；本课合并已经提交后，不能再用它撤销。
- 本课不使用 git reset --hard、git clean -f、force push 或 git rebase，也不通过删除仓库或重写历史来掩盖报错。
- 如果分支删除被拒绝，不改用 git branch -D 强删；先保留分支并检查未合并修改