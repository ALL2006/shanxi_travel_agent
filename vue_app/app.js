// Vue应用主文件
const { createApp } = Vue;

// 组件库定义
// 主题切换组件
const ThemeToggle = {
    template: `
        <button 
            class="theme-toggle" 
            @click="$emit('toggle')"
            :title="title"
        >
            {{ icon }}
        </button>
    `,
    props: {
        currentTheme: {
            type: String,
            default: 'light'
        }
    },
    computed: {
        icon() {
            return this.currentTheme === 'light' ? '🌙' : '☀️';
        },
        title() {
            return this.currentTheme === 'light' ? '切换到暗色模式' : '切换到明亮模式';
        }
    }
};

// 模式选择器组件
const ModeSelector = {
    template: `
        <div class="mode-selector">
            <button 
                v-for="mode in modes" 
                :key="mode.value"
                :class="['mode-button', { active: currentMode === mode.value }]"
                @click="$emit('mode-change', mode.value)"
            >
                <span class="icon">{{ mode.icon }}</span>
                {{ mode.label }}
            </button>
        </div>
    `,
    props: {
        currentMode: {
            type: String,
            default: 'online'
        }
    },
    data() {
        return {
            modes: [
                { value: 'online', label: '在线模式', icon: '🌐' },
                { value: 'offline', label: '离线模式', icon: '📴' },
                { value: 'fixed', label: '固定问答', icon: '📚' }
            ]
        };
    }
};

// 状态指示器组件
const StatusIndicator = {
    template: `
        <div class="status-indicator">
            <div :class="['status-badge', statusClass]">
                <span class="icon">{{ statusIcon }}</span>
                {{ statusText }}
            </div>
        </div>
    `,
    props: {
        isConnected: {
            type: Boolean,
            default: false
        }
    },
    computed: {
        statusClass() {
            return this.isConnected ? 'status-online' : 'status-offline';
        },
        statusIcon() {
            return this.isConnected ? '🔵' : '⚪';
        },
        statusText() {
            return this.isConnected ? '在线' : '离线';
        }
    }
};

// 消息气泡组件
const MessageBubble = {
    template: `
        <div :class="['message-bubble', type + '-message']">
            <div 
                class="message-content" 
                @dblclick="$emit('copy', content)"
                v-html="formattedContent"
            ></div>
            <div class="message-time">
                {{ formattedTime }}
            </div>
        </div>
    `,
    props: {
        content: {
            type: String,
            required: true
        },
        type: {
            type: String,
            default: 'user',
            validator: (value) => ['user', 'assistant'].includes(value)
        },
        timestamp: {
            type: String,
            default: () => new Date().toISOString()
        }
    },
    computed: {
        formattedContent() {
            // 简单的Markdown样式转换
            return this.content
                .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
                .replace(/\*(.*?)\*/g, '<em>$1</em>')
                .replace(/`(.*?)`/g, '<code>$1</code>')
                .replace(/\n/g, '<br>');
        },
        formattedTime() {
            const date = new Date(this.timestamp);
            return date.toLocaleTimeString('zh-CN', { 
                hour: '2-digit', 
                minute: '2-digit' 
            });
        }
    }
};

// 聊天输入组件
const ChatInput = {
    template: `
        <div class="input-container">
            <div class="input-wrapper">
                <textarea
                    ref="textarea"
                    v-model="inputValue"
                    @keydown="handleKeydown"
                    @input="handleInput"
                    :placeholder="placeholder"
                    :disabled="disabled"
                    class="chat-input"
                    rows="1"
                ></textarea>
                <button 
                    @click="$emit('send', inputValue)" 
                    :disabled="!canSend"
                    class="send-button"
                    :title="sendButtonTitle"
                >
                    {{ sendButtonIcon }}
                </button>
            </div>
        </div>
    `,
    props: {
        placeholder: {
            type: String,
            default: '请输入消息...'
        },
        disabled: {
            type: Boolean,
            default: false
        },
        isLoading: {
            type: Boolean,
            default: false
        }
    },
    data() {
        return {
            inputValue: ''
        };
    },
    computed: {
        canSend() {
            return this.inputValue.trim() && !this.disabled && !this.isLoading;
        },
        sendButtonIcon() {
            return this.isLoading ? '⏳' : '📤';
        },
        sendButtonTitle() {
            return this.isLoading ? '正在发送...' : '发送消息 (Ctrl+Enter)';
        }
    },
    methods: {
        handleKeydown(event) {
            if (event.key === 'Enter' && !event.shiftKey) {
                event.preventDefault();
                if (this.canSend) {
                    this.$emit('send', this.inputValue);
                }
            }
        },
        handleInput() {
            this.$nextTick(() => {
                this.autoResize();
            });
        },
        autoResize() {
            const textarea = this.$refs.textarea;
            textarea.style.height = 'auto';
            textarea.style.height = textarea.scrollHeight + 'px';
        }
    },
    mounted() {
        this.autoResize();
    }
};

// 加载指示器组件
const LoadingIndicator = {
    template: `
        <div class="loading-indicator">
            <div class="loading-spinner"></div>
            <span class="loading-text">{{ text }}</span>
        </div>
    `,
    props: {
        text: {
            type: String,
            default: '加载中...'
        }
    }
};

// 通知组件
const Notification = {
    template: `
        <div :class="['notification', type]">
            <span class="notification-icon">{{ icon }}</span>
            <span class="notification-message">{{ message }}</span>
            <button class="notification-close" @click="$emit('close')">×</button>
        </div>
    `,
    props: {
        message: {
            type: String,
            required: true
        },
        type: {
            type: String,
            default: 'info',
            validator: (value) => ['info', 'success', 'warning', 'error'].includes(value)
        }
    },
    computed: {
        icon() {
            const icons = {
                info: 'ℹ️',
                success: '✅',
                warning: '⚠️',
                error: '❌'
            };
            return icons[this.type];
        }
    }
};

// 头部导航组件
const AppHeader = {
    template: `
        <header class="app-header">
            <div class="header-content">
                <div class="header-left">
                    <h1 class="app-title">{{ title }}</h1>
                </div>
                <div class="header-right">
                    <slot name="actions"></slot>
                </div>
            </div>
        </header>
    `,
    props: {
        title: {
            type: String,
            default: '山西旅游智能助手'
        },
        currentTheme: {
            type: String,
            default: 'light'
        }
    }
};

// 聊天容器组件
const ChatContainer = {
    template: `
        <div class="chat-container">
            <div class="messages-container" ref="messagesContainer">
                <div 
                    v-for="message in messages" 
                    :key="message.id"
                    class="message-wrapper"
                    :class="message.type + '-message-wrapper'"
                >
                    <MessageBubble
                        :content="message.content"
                        :type="message.type"
                        :timestamp="message.timestamp"
                        @copy="$emit('copy', $event)"
                    />
                </div>
                <div v-if="isLoading" class="loading-wrapper">
                    <LoadingIndicator :text="loadingText" />
                </div>
            </div>
            <ChatInput
                :placeholder="placeholder"
                :disabled="disabled"
                :isLoading="isLoading"
                @send="$emit('send', $event)"
            />
        </div>
    `,
    props: {
        messages: {
            type: Array,
            default: () => []
        },
        isLoading: {
            type: Boolean,
            default: false
        },
        disabled: {
            type: Boolean,
            default: false
        },
        placeholder: {
            type: String,
            default: '请输入消息...'
        },
        loadingText: {
            type: String,
            default: '正在思考...'
        }
    },
    watch: {
        messages: {
            handler() {
                this.$nextTick(() => {
                    this.scrollToBottom();
                });
            },
            deep: true
        }
    },
    methods: {
        scrollToBottom() {
            const container = this.$refs.messagesContainer;
            if (container) {
                container.scrollTop = container.scrollHeight;
            }
        }
    },
    mounted() {
        this.scrollToBottom();
    }
};

// 通知容器组件
const NotificationContainer = {
    template: `
        <div class="notification-container">
            <Notification
                v-for="notification in notifications"
                :key="notification.id"
                :message="notification.message"
                :type="notification.type"
                @close="$emit('remove', notification.id)"
            />
        </div>
    `,
    props: {
        notifications: {
            type: Array,
            default: () => []
        }
    }
};

// 主题管理器
class ThemeManager {
    constructor() {
        this.currentTheme = localStorage.getItem('theme') || 'light';
        this.init();
    }
    
    init() {
        this.applyTheme(this.currentTheme);
    }
    
    applyTheme(theme) {
        document.documentElement.setAttribute('data-theme', theme);
        this.currentTheme = theme;
        localStorage.setItem('theme', theme);
    }
    
    toggleTheme() {
        const newTheme = this.currentTheme === 'light' ? 'dark' : 'light';
        this.applyTheme(newTheme);
        return newTheme;
    }
    
    getCurrentTheme() {
        return this.currentTheme;
    }
}

// 消息管理器
class MessageManager {
    constructor() {
        this.messages = JSON.parse(localStorage.getItem('chatMessages') || '[]');
    }
    
    addMessage(content, type, timestamp = new Date()) {
        const message = {
            id: Date.now() + Math.random(),
            content,
            type,
            timestamp: timestamp.toISOString()
        };
        
        this.messages.push(message);
        this.saveMessages();
        return message;
    }
    
    clearMessages() {
        this.messages = [];
        this.saveMessages();
    }
    
    saveMessages() {
        localStorage.setItem('chatMessages', JSON.stringify(this.messages));
    }
    
    getMessages() {
        return this.messages;
    }
}

// 通知管理器
class NotificationManager {
    constructor() {
        this.notifications = [];
        this.nextId = 1;
    }
    
    show(message, type = 'info', duration = 5000) {
        const id = this.nextId++;
        const notification = { id, message, type, duration };
        
        this.notifications.push(notification);
        
        // 自动移除通知
        if (duration > 0) {
            setTimeout(() => {
                this.remove(id);
            }, duration);
        }
        
        return id;
    }
    
    remove(id) {
        this.notifications = this.notifications.filter(n => n.id !== id);
    }
    
    clear() {
        this.notifications = [];
    }
}

// 智能体管理器
class AgentManager {
    constructor() {
        this.currentMode = localStorage.getItem('currentMode') || 'online';
        this.isConnected = false;
        this.isLoading = false;
    }
    
    setMode(mode) {
        this.currentMode = mode;
        localStorage.setItem('currentMode', mode);
        this.updateConnectionStatus();
    }
    
    getMode() {
        return this.currentMode;
    }
    
    updateConnectionStatus() {
        // 模拟连接状态检查
        this.isConnected = this.currentMode === 'online';
        return this.isConnected;
    }
    
    async sendMessage(message) {
        this.isLoading = true;
        
        try {
            // 模拟API调用延迟
            await new Promise(resolve => setTimeout(resolve, 1000 + Math.random() * 2000));
            
            // 根据模式生成不同的回复
            let response;
            switch (this.currentMode) {
                case 'online':
                    response = this.generateOnlineResponse(message);
                    break;
                case 'offline':
                    response = this.generateOfflineResponse(message);
                    break;
                case 'fixed':
                    response = this.generateFixedResponse(message);
                    break;
                default:
                    response = "抱歉，当前模式暂不可用";
            }
            
            return response;
        } catch (error) {
            console.error('发送消息失败:', error);
            return "抱歉，消息发送失败，请稍后重试";
        } finally {
            this.isLoading = false;
        }
    }
    
    generateOnlineResponse(message) {
        const responses = [
            `基于您的查询"${message}"，我为您提供以下山西旅游建议：`,
            `关于"${message}"的山西旅游信息如下：`,
            `针对您的问题"${message}"，山西有以下相关景点推荐：`
        ];
        
        const baseResponse = responses[Math.floor(Math.random() * responses.length)];
        const details = this.getTourismDetails(message);
        
        return `${baseResponse}\n\n${details}`;
    }
    
    generateOfflineResponse(message) {
        return `离线模式：关于"${message}"的山西旅游信息将在连接恢复后为您提供。`;
    }
    
    generateFixedResponse(message) {
        const fixedResponses = {
            '忻州古城': '忻州古城位于山西省忻州市，是一座保存完好的明清古城。主要景点有：古城墙、文庙、武庙、钟鼓楼等。建议游玩时间：半天到一天。',
            '平遥古城': '平遥古城是中国保存最完整的四大古城之一，被列入世界文化遗产。主要景点：古城墙、日升昌票号、县衙、明清街等。',
            '五台山': '五台山是中国佛教四大名山之一，文殊菩萨道场。主要寺庙：显通寺、塔院寺、菩萨顶等。最佳季节：夏季。',
            '云冈石窟': '云冈石窟位于大同市，是中国三大石窟之一。开凿于北魏时期，现存主要洞窟45个，造像5万余尊。',
            '壶口瀑布': '壶口瀑布是黄河上最大的瀑布，位于山西吉县和陕西宜川县交界处。最佳观赏期：4-5月和9-10月。'
        };
        
        for (const [keyword, response] of Object.entries(fixedResponses)) {
            if (message.toLowerCase().includes(keyword.toLowerCase())) {
                return response;
            }
        }
        
        return '固定模式：请输入具体的山西旅游景点名称，如"平遥古城"、"五台山"等，我将为您提供详细信息。';
    }
    
    getTourismDetails(keyword) {
        const details = {
            '忻州古城': `📍 **忻州古城旅游指南**

🏰 **主要景点：**
• 古城墙：周长约3公里，可登墙远眺
• 文庙：祭祀孔子的场所，建筑精美
• 武庙：供奉关羽的庙宇
• 钟鼓楼：古城中心的地标建筑

⏰ **开放时间：** 8:00-18:00
🎫 **门票价格：** 免费（部分景点收费）
🚗 **交通方式：** 从太原乘坐高铁约1小时

💡 **游玩建议：**
• 最佳季节：春秋两季
• 建议游玩：半天时间
• 特色美食：忻州刀削面、羊肉泡馍`,
            
            '平遥古城': `📍 **平遥古城深度游**

🏯 **世界文化遗产：**
• 古城墙：中国现存最完整的县级城墙
• 日升昌票号：中国第一家票号
• 平遥县衙：保存最完整的古代县衙
• 明清街：传统商业街区

⏰ **开放时间：** 全天（景点8:00-18:00）
🎫 **通票价格：** 125元/人
🚄 **交通：** 太原到平遥高铁30分钟

🌟 **特色体验：**
• 《又见平遥》实景演出
• 古城民宿住宿
• 传统手工艺品购买`,
            
            '五台山': `📍 **五台山朝圣之旅**

🙏 **佛教圣地：**
• 显通寺：五台山最大寺庙
• 塔院寺：大白塔所在地
• 菩萨顶：皇家寺庙，金碧辉煌
• 黛螺顶：小朝台必经之地

⏰ **最佳季节：** 6-9月
🎫 **进山门票：** 135元/人
🚌 **交通：** 太原到五台山大巴3小时

📿 **朝台路线：**
• 大朝台：徒步五台，需2-3天
• 小朝台：登黛螺顶，半天时间
• 寺庙巡礼：重点寺庙参观`
        };
        
        for (const [key, detail] of Object.entries(details)) {
            if (keyword.toLowerCase().includes(key.toLowerCase())) {
                return detail;
            }
        }
        
        return `关于"${keyword}"的详细信息：\n山西拥有丰富的旅游资源，包括古城、名山、石窟等多种类型。建议您提供更具体的景点名称，我将为您提供详细的旅游指南。`;
    }
}

// 创建Vue应用
const app = createApp({
    data() {
        return {
            themeManager: new ThemeManager(),
            messageManager: new MessageManager(),
            notificationManager: new NotificationManager(),
            agentManager: new AgentManager(),
            
            // 响应式数据
            currentTheme: 'light',
            messages: [],
            notifications: [],
            currentMode: 'online',
            isConnected: false,
            isLoading: false,
            
            // UI状态
            inputMessage: '',
            isScrolling: false
        };
    },
    
    created() {
        this.initializeApp();
    },
    
    mounted() {
        this.scrollToBottom();
        this.setupEventListeners();
    },
    
    methods: {
        // 初始化应用
        initializeApp() {
            this.currentTheme = this.themeManager.getCurrentTheme();
            this.messages = this.messageManager.getMessages();
            this.currentMode = this.agentManager.getMode();
            this.isConnected = this.agentManager.updateConnectionStatus();
            
            // 显示欢迎消息
            if (this.messages.length === 0) {
                this.addWelcomeMessage();
            }
        },
        
        // 添加欢迎消息
        addWelcomeMessage() {
            const welcomeMessage = `欢迎使用山西旅游智能助手！\n\n💡 **使用指南：**\n• 选择上方模式切换不同功能\n• 输入问题获取山西旅游信息\n• 支持在线搜索和离线问答\n\n🌄 **热门景点：** 平遥古城、五台山、云冈石窟、忻州古城等`;
            
            this.messageManager.addMessage(welcomeMessage, 'assistant');
            this.messages = this.messageManager.getMessages();
        },
        
        // 设置事件监听器
        setupEventListeners() {
            // 键盘事件
            document.addEventListener('keydown', (e) => {
                if (e.key === 'Enter' && e.ctrlKey) {
                    this.sendMessage();
                }
            });
            
            // 响应式监听
            window.addEventListener('resize', this.handleResize);
        },
        
        // 处理窗口大小变化
        handleResize() {
            // 可以添加响应式逻辑
        },
        
        // 切换主题
        toggleTheme() {
            this.currentTheme = this.themeManager.toggleTheme();
            this.showNotification(`已切换到${this.currentTheme === 'light' ? '明亮' : '暗色'}主题`, 'success', 2000);
        },
        
        // 切换模式
        switchMode(mode) {
            if (this.currentMode === mode) return;
            
            this.currentMode = mode;
            this.agentManager.setMode(mode);
            this.isConnected = this.agentManager.updateConnectionStatus();
            
            const modeNames = {
                online: '在线模式',
                offline: '离线模式', 
                fixed: '固定问答模式'
            };
            
            this.showNotification(`已切换到${modeNames[mode]}`, 'info', 3000);
        },
        
        // 发送消息
        async sendMessage() {
            if (!this.inputMessage.trim() || this.isLoading) return;
            
            const message = this.inputMessage.trim();
            this.inputMessage = '';
            
            // 添加用户消息
            this.messageManager.addMessage(message, 'user');
            this.messages = this.messageManager.getMessages();
            
            this.scrollToBottom();
            this.isLoading = true;
            
            try {
                // 发送到智能体
                const response = await this.agentManager.sendMessage(message);
                
                // 添加助手回复
                this.messageManager.addMessage(response, 'assistant');
                this.messages = this.messageManager.getMessages();
                
                this.scrollToBottom();
                
            } catch (error) {
                console.error('发送消息失败:', error);
                this.showNotification('消息发送失败，请重试', 'error');
            } finally {
                this.isLoading = false;
            }
        },
        
        // 清空聊天记录
        clearChat() {
            this.messageManager.clearMessages();
            this.messages = [];
            this.addWelcomeMessage();
            this.showNotification('聊天记录已清空', 'info', 2000);
        },
        
        // 显示通知
        showNotification(message, type = 'info', duration = 5000) {
            this.notificationManager.show(message, type, duration);
            this.notifications = [...this.notificationManager.notifications];
        },
        
        // 关闭通知
        closeNotification(id) {
            this.notificationManager.remove(id);
            this.notifications = [...this.notificationManager.notifications];
        },
        
        // 滚动到底部
        scrollToBottom() {
            this.$nextTick(() => {
                const container = this.$refs.messagesContainer;
                if (container) {
                    container.scrollTop = container.scrollHeight;
                }
            });
        },
        
        // 格式化时间
        formatTime(timestamp) {
            const date = new Date(timestamp);
            return date.toLocaleTimeString('zh-CN', { 
                hour: '2-digit', 
                minute: '2-digit' 
            });
        },
        
        // 处理输入框回车
        handleInputKeydown(e) {
            if (e.key === 'Enter' && !e.shiftKey) {
                e.preventDefault();
                this.sendMessage();
            }
        },
        
        // 复制消息内容
        copyMessage(content) {
            navigator.clipboard.writeText(content).then(() => {
                this.showNotification('消息已复制到剪贴板', 'success', 2000);
            }).catch(() => {
                this.showNotification('复制失败', 'error');
            });
        }
    },
    
    computed: {
        // 计算属性：连接状态文本
        connectionStatusText() {
            return this.isConnected ? '在线' : '离线';
        },
        
        // 计算属性：连接状态类名
        connectionStatusClass() {
            return this.isConnected ? 'status-online' : 'status-offline';
        },
        
        // 计算属性：是否可以发送消息
        canSendMessage() {
            return this.inputMessage.trim() && !this.isLoading;
        },
        
        // 计算属性：模式按钮激活状态
        modeButtonClass() {
            return (mode) => ({
                'mode-button': true,
                'active': this.currentMode === mode
            });
        }
    },
    
    watch: {
        // 监听消息变化，自动滚动
        messages: {
            handler() {
                this.scrollToBottom();
            },
            deep: true
        },
        
        // 监听通知变化
        'notificationManager.notifications': {
            handler(newNotifications) {
                this.notifications = newNotifications;
            },
            deep: true
        }
    }
});

// 注册全局组件（如果需要的话）
app.component('message-bubble', {
    props: ['message'],
    template: `
        <div :class="['message-bubble', message.type + '-message']">
            <div class="message-content" @dblclick="$emit('copy', message.content)">
                {{ message.content }}
            </div>
            <div class="message-time">
                {{ formatTime(message.timestamp) }}
            </div>
        </div>
    `,
    methods: {
        formatTime(timestamp) {
            const date = new Date(timestamp);
            return date.toLocaleTimeString('zh-CN', { 
                hour: '2-digit', 
                minute: '2-digit' 
            });
        }
    }
});

// 挂载应用
app.mount('#app');

// 导出主要类供其他模块使用
window.ThemeManager = ThemeManager;
window.MessageManager = MessageManager;
window.NotificationManager = NotificationManager;
window.AgentManager = AgentManager;