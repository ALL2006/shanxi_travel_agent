# 山西文旅智能助手 - 团队协作快速上手

## 🚀 10分钟快速开始

### 第一步：配置环境（只需要做一次）

#### 1. 安装Git
```bash
# Windows: 下载 https://git-scm.com/download/win
# Mac: brew install git
# Ubuntu: sudo apt-get install git
```

#### 2. 配置Git用户信息
```bash
git config --global user.name "你的名字"  # 例如：张三
git config --global user.email "你的邮箱"  # 例如：zhangsan@example.com
```

#### 3. 生成并配置SSH密钥
```bash
# 生成密钥（一路回车）
ssh-keygen -t rsa -C "你的邮箱"

# 复制公钥
clip < ~/.ssh/id_rsa.pub  # Windows
pbcopy < ~/.ssh/id_rsa.pub  # Mac
# Linux: cat ~/.ssh/id_rsa.pub 并手动复制

# 添加到码云
# 访问 https://gitee.com/profile/sshkeys
# 粘贴公钥并保存
```

### 第二步：克隆项目

#### 1. 在码云创建仓库
- 访问 https://gitee.com
- 创建新仓库：`shanxi-travel-agent`
- 选择私有
- 初始化README

#### 2. 克隆到本地
```bash
# SSH方式（推荐，需要配置SSH密钥）
git clone git@gitee.com:haobinjun/shanxi_travel_agent.git

# 或HTTPS方式
git clone https://gitee.com/haobinjun/shanxi_travel_agent.git
cd shanxi_travel_agent
```

### 第三步：创建个人分支

```bash
# 使用脚本创建（推荐）
python setup_gitee_branches.py create zhangsan  # 根据你的用户名修改

# 或手动创建
git checkout -b feature/zhangsan-online  # 张三使用这个
git checkout -b feature/lisi-offline     # 李四使用这个
git checkout -b feature/wangwu-launcher  # 王五使用这个
git checkout -b feature/zhaoliu-core     # 赵六使用这个

# 推送到远程
git push -u origin feature/你的分支名
```

### 第四步：PyCharm配置

#### 1. 打开项目
- File → Open → 选择项目文件夹
- 等待索引完成

#### 2. 配置Git
- File → Settings → Version Control → Git
- 确认Path to Git executable已配置

#### 3. 切换分支
- 右下角点击分支名
- 选择你的个人分支

## 💻 日常开发流程

### 开发新功能
```bash
# 1. 确保在正确分支
git checkout feature/你的分支名

# 2. 同步最新代码
git pull origin develop

# 3. 开发代码...
# 修改你的文件

# 4. 提交代码（PyCharm中按Ctrl+K）
# 或命令行：
git add .
git commit -m "feat: 添加新功能描述"

# 5. 推送到远程
git push origin feature/你的分支名
```

### 创建Pull Request
1. 访问码云仓库页面
2. 点击 "Pull Requests"
3. 点击 "New Pull Request"
4. 源分支：选择你的个人分支
5. 目标分支：选择 develop
6. 填写描述，创建PR

### 代码审查
1. 其他成员会收到PR通知
2. 查看代码变更
3. 提出修改建议或 approve
4. 修改后重新提交

## 🛡️ 代码保护规则

### 分支保护
- **main分支**：禁止直接push，必须通过PR
- **develop分支**：禁止直接push，必须通过PR
- **个人分支**：可以自由push

### 权限设置
- 每个成员只能直接push自己的分支
- 合并到main/develop需要其他成员审核
- 至少2个approve才能合并

## 📋 个人负责模块

| 成员 | 分支名 | 负责文件 | 提交前缀 |
|-----|-------|---------|---------|
| 张三 | feature/zhangsan-online | apps/online_*.py | feat(zhangsan) |
| 李四 | feature/lisi-offline | apps/offline_*.py | feat(lisi) |
| 王五 | feature/wangwu-launcher | launcher*.py, start.py | feat(wangwu) |
| 赵六 | feature/zhaoliu-core | api/, agents/, utils/ | feat(zhaoliu) |

## 🚨 注意事项

### DOs（应该做的）
- ✅ 经常同步最新代码
- ✅ 小步提交，及时push
- ✅ 只修改自己负责的模块
- ✅ 写清晰的commit信息
- ✅ 及时审核他人的PR

### DON'Ts（不应该做的）
- ❌ 不要直接修改main或develop分支
- ❌ 不要修改他人的代码
- ❌ 不要提交敏感信息（API密钥等）
- ❌ 不要push大量未测试的代码
- ❌ 不要强制push到受保护分支

## 🆘 常见问题

### Q: Push失败怎么办？
A: 检查是否在正确分支，确认有权限

### Q: 如何解决代码冲突？
A:
```bash
git pull origin develop  # 拉取最新代码
# 手动解决冲突
git add .
git commit -m "resolve conflicts"
git push
```

### Q: 如何查看历史？
A: PyCharm中Alt+`或命令行`git log --oneline`

### Q: 如何撤销提交？
A:
```bash
git reset --soft HEAD~1  # 撤销最后一次提交
git reset --hard HEAD~1  # 撤销并删除更改
```

## 📞 获取帮助

1. **文档**：查看 GITEE_COLLABORATION_GUIDE.md
2. **问题**：在PR中讨论
3. **紧急**：微信群联系
4. **Git命令**：查看 setup_gitee_branches.py --help

---

**记住**：每个人都有自己的独立分支，不会相互干扰！