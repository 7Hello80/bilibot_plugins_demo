import plugin_dev
import time

class Plugin(plugin_dev.MessagePlugin):
    def __init__(self, bot_manager=None, config_manager=None, plugin_config=None):
        super().__init__(bot_manager, config_manager, plugin_config)
        self.version = "1.0.0"
        self.message_count = 0
        
        # 注册消息处理器
        self.register_message_handler(self.handle_test_message)
        self.register_command("test", self.handle_test_command, "测试命令")
        self.register_command("stats", self.handle_stats_command, "查看统计")
        
        # 注册事件处理器
        self.register_event_handler('bot_start', self.on_bot_start)
        self.register_event_handler('message_received', self.on_message_received)
    
    def on_load(self):
        """插件加载时调用"""
        self.logger.info("=== 测试插件加载成功 ===")
        self.logger.info(f"插件名称: {self.name}")
        self.logger.info(f"插件版本: {self.version}")
        self.logger.info(f"机器人数量: {len(self.get_bot_accounts()) if self.bot_manager else 0}")
        self.logger.info("=== 测试插件初始化完成 ===")
        
        # 启动一个定时任务来测试调度器
        def test_task():
            self.logger.info("测试插件定时任务执行中...")
        
        self.scheduler.schedule_interval(30, test_task)
    
    def on_unload(self):
        """插件卸载时调用"""
        self.logger.info("=== 测试插件卸载 ===")
    
    def handle_test_message(self, message_data):
        """处理测试消息"""
        content = message_data.get('content', '')
        sender_uid = message_data.get('sender_uid')
        
        self.logger.info(f"收到消息: {content} (来自: {sender_uid})")
        
        # 测试关键词回复
        test_keywords = {
            '测试': '测试插件正常工作！',
            'hello': 'Hello from test plugin!',
            '时间': f'当前时间: {self.utils.format_time()}'
        }
        
        for keyword, reply in test_keywords.items():
            if keyword in content:
                self.logger.info(f"匹配关键词: {keyword} -> {reply}")
                return reply
        
        return None
    
    def handle_test_command(self, message_data, args):
        """处理测试命令"""
        return f"测试命令执行成功！参数: {args}"
    
    def handle_stats_command(self, message_data, args):
        """处理统计命令"""
        return f"消息统计: 共处理 {self.message_count} 条消息"
    
    def on_bot_start(self, data):
        """机器人启动事件"""
        self.logger.info("=== 机器人启动事件触发 ===")
    
    def on_message_received(self, data):
        """消息接收事件"""
        self.message_count += 1
        self.logger.info(f"消息接收事件: 第 {self.message_count} 条消息")