# 山西文旅智能助手 - 码云团队协作指南

## 一、仓库架构设计

### 1.1 码云仓库结构
```
shanxi-travel-agent/              # 主仓库
├── main                          # 主分支（生产环境）
├── develop                       # 开发分支（测试环境）
├── feature/张三-online-app       # 张三的个人分支
├── feature/李四-offline-app      # 李四的个人分支
├── feature/王五-launcher         # 王五的个人分支
└── feature/赵六-core-api         # 赵六的个人分支
```

### 1.2 成员分工
| 成员 | 负责模块 | 个人分支 | 代码目录 |
|-----|---------|---------|---------|
| 张三 | 在线版应用 | feature/zhangsan-online | apps/online_app*.py |
| 李四 | 离线版应用 | feature/lisi-offline | apps/offline_app*.py |
| 王五 | 启动器 | feature/wangwu-launcher | launcher*.py, start.py |
| 赵六 | 核心API | feature/zhaoliu-core | api/, agents/, utils/ |

## 二、码云仓库设置步骤

### 2.1 创建主仓库
1. 登录码云（gitee.com）
2. 创建新仓库：`shanxi-travel-agent`
3. 设为私有仓库（保护源代码）
4. 初始化README.md

### 2.2 邀请团队成员
1. 进入仓库设置 → 协作者管理
2. 添加成员，分配权限：
   - 角色：开发者
   - 权限：读取、写入
3. **重要**：不要给管理员权限

### 2.3 设置分支保护规则
进入仓库设置 → 分支保护：

**保护主分支（main）**
- ✅ 禁止强制推送
- ✅ 需要Pull Request审核
- ✅ 要求通过所有状态检查
- ✅ 指定审核者（至少2人）

**保护开发分支（develop）**
- ✅ 禁止强制推送
- ✅ 需要Pull Request审核

## 三、Git工作流

### 3.1 初始化流程
```bash
# 1. 克隆仓库
git clone https://gitee.com/haobinjun/shanxi_travel_agent.git
cd shanxi_travel_agent

# 2. 创建个人分支（以张三为例）
git checkout -b feature/zhangsan-online

# 3. 推送分支到远程
git push -u origin feature/zhangsan-online
```

### 3.2 日常开发流程
```bash
# 1. 切换到个人分支
git checkout feature/zhangsan-online

# 2. 同步最新代码
git fetch origin
git rebase origin/develop

# 3. 开发和提交
git add .
git commit -m "feat: 优化在线版API调用性能"

# 4. 推送个人分支
git push origin feature/zhangsan-online

# 5. 创建Pull Request到develop分支
```

### 3.3 合并流程
1. 在码云上创建Pull Request
2. 选择源分支：feature/zhangsan-online
3. 选择目标分支：develop
4. 填写PR描述
5. 指定代码审查者（其他成员）
6. 等待审核和合并

## 四、PyCharm/IntelliJ IDEA 配置

### 4.1 配置Git
1. File → Settings → Version Control → Git
   - Path to Git executable: 选择git路径
   - SSH executable: Built-in

### 4.2 配置码云账号
```bash
# 配置用户信息
git config --global user.name "你的名字"
git config --global user.email "你的邮箱"

# 配置SSH密钥
ssh-keygen -t rsa -C "你的邮箱"
# 将公钥添加到码云账户设置
```

### 4.3 IDE中的Git操作
1. **切换分支**：
   - 右下角Git分支切换器
   - 或Ctrl+Shift+` 打开Git窗口

2. **提交代码**：
   - Ctrl+K 打开Commit窗口
   - 选择要提交的文件
   - 填写提交信息
   - 选择Commit and Push

3. **创建分支**：
   - 右下角 → New Branch
   - 输入分支名：feature/你的名字-模块

4. **Pull Request**：
   - 提交后IDE会提示创建PR
   - 点击链接在浏览器中打开

### 4.4 IDE中的代码审查
1. 安装插件：
   - GitToolBox（显示作者和提交信息）
   - CodeGlance（代码预览）
   - Rainbow Brackets（括号高亮）

2. 查看代码变更：
   - Ctrl+Alt+Shift+A：Annotate（显示每行修改者）
   - Alt+`：Show Git History

## 五、协作规范

### 5.1 提交信息规范
```
feat: 新功能
fix: 修复bug
docs: 文档更新
style: 代码格式
refactor: 重构
test: 测试
chore: 构建/工具

示例：
feat(zhangsan): 添加在线版DeepSeek API集成
fix(lisi): 修复离线版搜索算法问题
```

### 5.2 Pull Request模板
在码云仓库设置中添加PR模板：
```markdown
## 变更内容
- [ ] 新增功能
- [ ] 修复问题
- [ ] 性能优化

## 测试
- [ ] 单元测试通过
- [ ] 集成测试通过
- [ ] 手动测试完成

## 检查清单
- [ ] 代码符合规范
- [ ] 已更新文档
- [ ] 无测试错误
- [ ] 已自测通过
```

### 5.3 代码审查规则
1. **审查内容**：
   - 代码逻辑和实现
   - 性能和安全
   - 代码风格
   - 测试覆盖

2. **审查流程**：
   - PR创建后自动通知其他成员
   - 至少需要2个人审核
   - 提出修改建议或直接 approve
   - 修改后重新提交

## 六、冲突解决

### 6.1 避免冲突的最佳实践
1. 经常同步主分支代码
2. 小步提交，不要积压大量修改
3. 只修改自己负责的模块
4. 提交前先pull最新代码

### 6.2 解决冲突步骤
1. `git pull` 时遇到冲突
2. 在IDE中打开冲突文件
3. 使用IDE的Merge Tool
4. 选择保留的代码版本
5. 标记为已解决
6. 提交合并结果

## 七、持续集成

### 7.1 Gitee Go CI/CD
在根目录创建 `.workflow` 文件：
```yaml
name: CI/CD Pipeline
on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ develop ]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v2
    - name: Set up Python
      uses: actions/setup-python@v2
      with:
        python-version: 3.8
    - name: Install dependencies
      run: |
        pip install -r requirements.txt
    - name: Run tests
      run: |
        python -m pytest tests/
```

## 八、故障处理

### 8.1 常见问题
1. **Push失败**：
   - 检查分支保护规则
   - 确认有合并权限
   - 检查是否需要审核

2. **冲突过多**：
   - 使用 `git rebase` 而不是 `git merge`
   - 或者先merge再rebase

3. **权限问题**：
   - 检查SSH密钥配置
   - 确认仓库权限设置

## 九、最佳实践

1. **每日工作流**：
   - 开始工作前：git pull
   - 定期提交：每完成一个小功能就commit
   - 下班前：git push
   - 每周创建PR合并到develop

2. **代码管理**：
   - 使用.gitignore忽略不需要的文件
   - 不要提交敏感信息（API密钥等）
   - 保持commit信息清晰有意义

3. **团队协作**：
   - 及时审核他人的PR
   - 建设性地提出修改意见
   - 保持良好的沟通

## 十、联系方式

- 技术问题：在PR中讨论
- 紧急问题：微信群或电话
- 项目进展：定期周会同步