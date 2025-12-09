// Vue组件库 - 可复用的UI组件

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
                    this.inputValue = '';
                }
            }
            
            // Ctrl+Enter 快捷键
            if (event.key === 'Enter' && event.ctrlKey) {
                event.preventDefault();
                if (this.canSend) {
                    this.$emit('send', this.inputValue);
                    this.inputValue = '';
                }
            }
        },
        handleInput() {
            // 自动调整文本域高度
            this.$nextTick(() => {
                const textarea = this.$refs.textarea;
                if (textarea) {
                    textarea.style.height = 'auto';
                    textarea.style.height = Math.min(textarea.scrollHeight, 120) + 'px';
                }
            });
        },
        clear() {
            this.inputValue = '';
        },
        focus() {
            this.$refs.textarea?.focus();
        }
    },
    mounted() {
        // 添加全局快捷键
        const handleGlobalKeydown = (event) => {
            if (event.key === 'Enter' && event.ctrlKey && !this.disabled) {
                event.preventDefault();
                if (this.canSend) {
                    this.$emit('send', this.inputValue);
                    this.inputValue = '';
                }
            }
        };
        
        document.addEventListener('keydown', handleGlobalKeydown);
        this.$once('hook:beforeDestroy', () => {
            document.removeEventListener('keydown', handleGlobalKeydown);
        });
    }
};

// 加载指示器组件
const LoadingIndicator = {
    template: `
        <div class="loading-container">
            <div class="loading-dots">
                <div class="loading-dot"></div>
                <div class="loading-dot"></div>
                <div class="loading-dot"></div>
            </div>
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
        <div 
            v-if="visible"
            :class="['notification', type]"
            :style="notificationStyle"
        >
            <span>{{ message }}</span>
            <button 
                v-if="closable"
                @click="close" 
                class="notification-close"
                title="关闭"
            >
                ×
            </button>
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
            validator: (value) => ['success', 'error', 'warning', 'info'].includes(value)
        },
        duration: {
            type: Number,
            default: 5000
        },
        closable: {
            type: Boolean,
            default: true
        }
    },
    data() {
        return {
            visible: true,
            timer: null
        };
    },
    computed: {
        notificationStyle() {
            return {
                '--notification-bg': this.getBackgroundColor(),
                '--notification-color': this.getTextColor()
            };
        }
    },
    methods: {
        close() {
            this.visible = false;
            this.$emit('close');
        },
        getBackgroundColor() {
            const colors = {
                success: 'var(--success-color)',
                error: 'var(--error-color)',
                warning: 'var(--warning-color)',
                info: 'var(--info-color)'
            };
            return colors[this.type] || colors.info;
        },
        getTextColor() {
            return this.type === 'warning' ? 'var(--text-primary)' : 'white';
        }
    },
    mounted() {
        if (this.duration > 0) {
            this.timer = setTimeout(() => {
                this.close();
            }, this.duration);
        }
    },
    beforeDestroy() {
        if (this.timer) {
            clearTimeout(this.timer);
        }
    }
};

// 通知容器组件
const NotificationContainer = {
    template: `
        <div class="notifications">
            <Notification
                v-for="notification in notifications"
                :key="notification.id"
                :message="notification.message"
                :type="notification.type"
                :duration="notification.duration"
                @close="removeNotification(notification.id)"
            />
        </div>
    `,
    props: {
        notifications: {
            type: Array,
            default: () => []
        }
    },
    methods: {
        removeNotification(id) {
            this.$emit('remove', id);
        }
    }
};

// 头部导航组件
const AppHeader = {
    template: `
        <header class="app-header">
            <div class="header-content">
                <div class="app-title">
                    <span class="icon">🌄</span>
                    {{ title }}
                </div>
                <div class="header-actions">
                    <slot name="actions">
                        <ThemeToggle 
                            :current-theme="currentTheme"
                            @toggle="$emit('theme-toggle')"
                        />
                    </slot>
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
    },
    components: {
        ThemeToggle
    }
};

// 聊天容器组件
const ChatContainer = {
    template: `
        <div class="chat-container">
            <div 
                ref="messagesContainer"
                class="messages-container"
                @scroll="handleScroll"
            >
                <MessageBubble
                    v-for="message in messages"
                    :key="message.id"
                    :content="message.content"
                    :type="message.type"
                    :timestamp="message.timestamp"
                    @copy="$emit('copy', $event)"
                />
                
                <LoadingIndicator 
                    v-if="isLoading" 
                    :text="loadingText"
                />
            </div>
            
            <ChatInput
                v-model="inputValue"
                :disabled="disabled"
                :is-loading="isLoading"
                :placeholder="placeholder"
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
            default: '智能助手正在思考...'
        }
    },
    data() {
        return {
            inputValue: '',
            isScrolling: false
        };
    },
    components: {
        MessageBubble,
        ChatInput,
        LoadingIndicator
    },
    methods: {
        handleScroll() {
            this.isScrolling = true;
            clearTimeout(this.scrollTimeout);
            this.scrollTimeout = setTimeout(() => {
                this.isScrolling = false;
            }, 100);
        },
        scrollToBottom() {
            if (!this.isScrolling) {
                this.$nextTick(() => {
                    const container = this.$refs.messagesContainer;
                    if (container) {
                        container.scrollTop = container.scrollHeight;
                    }
                });
            }
        },
        clearInput() {
            this.inputValue = '';
        },
        focusInput() {
            this.$refs.chatInput?.focus();
        }
    },
    watch: {
        messages: {
            handler() {
                this.scrollToBottom();
            },
            deep: true
        }
    },
    mounted() {
        this.scrollToBottom();
    }
};

// 导出所有组件
window.VueComponents = {
    ThemeToggle,
    ModeSelector,
    StatusIndicator,
    MessageBubble,
    ChatInput,
    LoadingIndicator,
    Notification,
    NotificationContainer,
    AppHeader,
    ChatContainer
};

// 自动注册组件（如果Vue可用）
if (typeof Vue !== 'undefined') {
    const { createApp } = Vue;
    
    Object.entries(window.VueComponents).forEach(([name, component]) => {
        Vue.component(name, component);
    });
}