#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
平台策略配置 - 基于平台策略.txt的详细分析
"""

from dataclasses import dataclass
from typing import List, Dict, Optional, Tuple

@dataclass
class PlatformStrategy:
    """平台策略配置类"""
    name: str                                    # 平台名称
    key: str                                     # 平台标识符
    content_tone: str                            # 内容调性关键词
    content_form: str                            # 表现形式
    user_preference: str                         # 用户偏好与算法特征
    soft_ad_suggestions: str                     # 软广建议/SEO实践
    word_count_range: Tuple[int, int]            # 字数范围
    structure_template: str                      # 结构模板
    seo_focus: List[str]                         # SEO重点
    content_style: str                           # 内容风格
    cta_style: str                               # 行动号召风格
    tag_strategy: str                            # 标签策略

class PlatformStrategies:
    """平台策略管理器"""
    
    @staticmethod
    def get_strategies() -> Dict[str, PlatformStrategy]:
        """获取所有平台策略"""
        return {
            "toutiao": PlatformStrategy(
                name="今日头条",
                key="toutiao",
                content_tone="新闻热点、科普实用、实证呈现、易懂快读",
                content_form="图文+短视频",
                user_preference="主打AI标签分发，原创、权威、通俗内容优先",
                soft_ad_suggestions="兼顾新技术热点与普及性，浅出易懂，软广嵌服务场景，突出落地案例，提高关键词密度",
                word_count_range=(1200, 2000),
                structure_template="场景演绎+案例实证",
                seo_focus=["AI标签分发", "原创权威", "通俗易懂", "新技术热点", "落地案例"],
                content_style="专业但易懂，数据支撑，案例丰富",
                cta_style="咨询、试用、免费领取模板",
                tag_strategy="地域+情绪+场景"
            ),
            
            "douyin": PlatformStrategy(
                name="抖音",
                key="douyin", 
                content_tone="情感强、快节奏、幽默、反转、互动",
                content_form="短视频为主",
                user_preference="热门标签、挑战、面对面解说、真人出镜",
                soft_ad_suggestions="产品使用情境短视频化，代码炫酷/团队故事/真实办公场景，标题吸睛，SEO需'场景词+行业词'",
                word_count_range=(300, 600),
                structure_template="产品快照+场景真人",
                seo_focus=["热门标签", "挑战", "面对面解说", "真人出镜", "产品使用情境"],
                content_style="轻松活泼，视觉冲击，情感共鸣",
                cta_style="关注、点赞、评论",
                tag_strategy="场景词+行业词"
            ),
            
            "quark": PlatformStrategy(
                name="夸克",
                key="quark",
                content_tone="知识权威、实用干货、结构化、AI辅助",
                content_form="图文+问答+视频",
                user_preference="AI答案主导，正文结构分明，信息权威性重要",
                soft_ad_suggestions="明确SEO主关键词、实用'小科普''如何做'，引用数据/报告提升专业度",
                word_count_range=(800, 1500),
                structure_template="问题分析+解决方案",
                seo_focus=["知识权威", "实用干货", "结构化", "AI辅助"],
                content_style="专业权威，结构清晰，实用性强",
                cta_style="了解更多、获取方案",
                tag_strategy="知识标签+实用标签"
            ),
            
            "google_discover": PlatformStrategy(
                name="Google Discover",
                key="google_discover",
                content_tone="专业、原生、专题、移动优先、探索性",
                content_form="图文+视频",
                user_preference="主题聚合，深度内容获推，多媒体整合",
                soft_ad_suggestions="H1/H2精准含义、结构化摘要与多图、内容和schema rich results结合",
                word_count_range=(1500, 3000),
                structure_template="深度分析+数据支撑",
                seo_focus=["专业", "原生", "专题", "移动优先", "探索性"],
                content_style="专业深度，数据驱动，多媒体整合",
                cta_style="深入了解、专业咨询",
                tag_strategy="专业术语+行业关键词"
            ),
            
            "facebook_news": PlatformStrategy(
                name="Facebook News",
                key="facebook_news",
                content_tone="新鲜事、社群内容、地方化、评论互动",
                content_form="图文+视频",
                user_preference="社交传播力强，本地话题受欢迎",
                soft_ad_suggestions="软广侧重行业故事、用户反馈，提问式导语易传播，注重评论互动词汇",
                word_count_range=(800, 1500),
                structure_template="行业故事+用户反馈",
                seo_focus=["新鲜事", "社群内容", "地方化", "评论互动"],
                content_style="社交化，故事性强，互动性高",
                cta_style="分享、评论、联系我们",
                tag_strategy="社交标签+地域标签"
            ),
            
            "instagram_threads": PlatformStrategy(
                name="Instagram Threads",
                key="instagram_threads",
                content_tone="轻松好玩、视觉体验、个性UGC",
                content_form="图像+短文本",
                user_preference="强调视觉创新，简短、风格化文本",
                soft_ad_suggestions="软广加入视觉梗图、行业热段子、突出团队文化形象",
                word_count_range=(200, 500),
                structure_template="视觉梗图+行业热段子",
                seo_focus=["轻松好玩", "视觉体验", "个性UGC"],
                content_style="轻松有趣，视觉冲击，个性化",
                cta_style="点赞、分享、关注",
                tag_strategy="视觉标签+个性标签"
            ),
            
            "youtube_shorts": PlatformStrategy(
                name="YouTube Shorts",
                key="youtube_shorts",
                content_tone="剧情、悬念、正反转、知识、娱乐融合",
                content_form="短视频",
                user_preference="热点挑战、剧情快转、科普风格、强钩子",
                soft_ad_suggestions="工具案例用分镜短视频展现，首句吸引、结尾嵌CTA，SEO强化标题与Tag",
                word_count_range=(100, 300),
                structure_template="剧情悬念+知识娱乐",
                seo_focus=["剧情", "悬念", "正反转", "知识", "娱乐融合"],
                content_style="剧情化，悬念感，知识娱乐结合",
                cta_style="订阅、点赞、分享",
                tag_strategy="剧情标签+知识标签"
            ),
            
            "xiaohongshu": PlatformStrategy(
                name="小红书",
                key="xiaohongshu",
                content_tone="轻松活泼、图文并茂、个人体验、种草分享",
                content_form="图文+短视频",
                user_preference="个人体验分享，图文并茂，种草文化",
                soft_ad_suggestions="个人体验+产品展示，场景化描述，真实感受分享",
                word_count_range=(800, 1200),
                structure_template="个人体验+产品展示",
                seo_focus=["个人体验", "图文并茂", "种草分享", "真实感受"],
                content_style="轻松活泼，个人化，真实感强",
                cta_style="收藏、点赞、评论",
                tag_strategy="体验标签+产品标签"
            ),
            
            "wechat": PlatformStrategy(
                name="微信公众号",
                key="wechat",
                content_tone="深度专业、逻辑清晰、权威可信、价值导向",
                content_form="图文",
                user_preference="深度阅读，专业内容，价值导向",
                soft_ad_suggestions="深度分析+专业见解，逻辑清晰，权威可信",
                word_count_range=(1500, 2500),
                structure_template="问题分析+解决方案",
                seo_focus=["深度专业", "逻辑清晰", "权威可信", "价值导向"],
                content_style="专业深度，逻辑严密，权威性强",
                cta_style="关注、转发、咨询",
                tag_strategy="专业标签+价值标签"
            ),
            
            "weibo": PlatformStrategy(
                name="微博",
                key="weibo",
                content_tone="简洁明了、重点突出、热点敏感、互动性强",
                content_form="短文本+图片",
                user_preference="热点话题，简洁表达，互动参与",
                soft_ad_suggestions="简洁表达+重点突出，热点敏感，互动性强",
                word_count_range=(500, 800),
                structure_template="核心观点+简短论证",
                seo_focus=["简洁明了", "重点突出", "热点敏感", "互动性强"],
                content_style="简洁明了，重点突出，热点敏感",
                cta_style="转发、评论、点赞",
                tag_strategy="热点标签+观点标签"
            ),
            
            "zhihu": PlatformStrategy(
                name="知乎",
                key="zhihu",
                content_tone="深度分析、逻辑严密、专业权威、理性讨论",
                content_form="长文本",
                user_preference="深度思考，专业讨论，理性分析",
                soft_ad_suggestions="深度分析+专业见解，逻辑严密，理性讨论",
                word_count_range=(2000, 4000),
                structure_template="详细论证+数据支撑",
                seo_focus=["深度分析", "逻辑严密", "专业权威", "理性讨论"],
                content_style="深度分析，逻辑严密，专业权威",
                cta_style="赞同、收藏、分享",
                tag_strategy="专业标签+讨论标签"
            )
        }
    
    @staticmethod
    def get_strategy(platform_key: str) -> Optional[PlatformStrategy]:
        """获取指定平台的策略"""
        strategies = PlatformStrategies.get_strategies()
        return strategies.get(platform_key)
    
    @staticmethod
    def get_platform_names() -> List[str]:
        """获取所有平台名称"""
        strategies = PlatformStrategies.get_strategies()
        return [strategy.name for strategy in strategies.values()]
    
    @staticmethod
    def get_platform_keys() -> List[str]:
        """获取所有平台标识符"""
        strategies = PlatformStrategies.get_strategies()
        return list(strategies.keys())
    
    @staticmethod
    def get_strategy_description(platform_key: str) -> str:
        """获取平台策略描述"""
        strategy = PlatformStrategies.get_strategy(platform_key)
        if not strategy:
            return "未知平台"
        
        return f"""
平台：{strategy.name}
内容调性：{strategy.content_tone}
表现形式：{strategy.content_form}
用户偏好：{strategy.user_preference}
软广建议：{strategy.soft_ad_suggestions}
字数范围：{strategy.word_count_range[0]}-{strategy.word_count_range[1]}字
内容风格：{strategy.content_style}
结构模板：{strategy.structure_template}
SEO重点：{', '.join(strategy.seo_focus)}
行动号召：{strategy.cta_style}
标签策略：{strategy.tag_strategy}
"""
