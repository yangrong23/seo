from dataclasses import dataclass
from typing import List, Dict, Optional

@dataclass
class PlatformStrategy:
    name: str
    word_count_range: tuple
    tone: str
    style: str
    content_focus: List[str]
    structure_requirements: Dict[str, any]
    seo_requirements: Dict[str, any]

class PlatformStrategies:
    """平台策略配置"""
    
    @staticmethod
    def get_strategies() -> Dict[str, PlatformStrategy]:
        return {
            "xiaohongshu": PlatformStrategy(
                name="小红书",
                word_count_range=(800, 1200),
                tone="轻松活泼",
                style="图文并茂",
                content_focus=["视觉效果", "实用性", "个性化体验"],
                structure_requirements={
                    "title_style": "吸引眼球",
                    "paragraph_length": "短小精悍",
                    "image_ratio": "40%",
                    "highlight_points": True
                },
                seo_requirements={
                    "hashtag_count": (3, 5),
                    "keyword_density": 0.02,
                    "image_alt_required": True
                }
            ),
            "wechat": PlatformStrategy(
                name="微信公众号",
                word_count_range=(1500, 2500),
                tone="深度专业",
                style="逻辑清晰",
                content_focus=["专业洞察", "行业分析", "解决方案"],
                structure_requirements={
                    "title_style": "专业权威",
                    "paragraph_length": "中等",
                    "image_ratio": "20%",
                    "need_summary": True
                },
                seo_requirements={
                    "keyword_density": 0.015,
                    "internal_links": True,
                    "reference_required": True
                }
            ),
            "weibo": PlatformStrategy(
                name="微博",
                word_count_range=(500, 800),
                tone="简洁明了",
                style="重点突出",
                content_focus=["核心信息", "快速传达", "话题互动"],
                structure_requirements={
                    "title_style": "直接明了",
                    "paragraph_length": "极短",
                    "image_ratio": "30%",
                    "need_hashtag": True
                },
                seo_requirements={
                    "hashtag_count": (2, 3),
                    "keyword_density": 0.03,
                    "topic_required": True
                }
            ),
            "zhihu": PlatformStrategy(
                name="知乎",
                word_count_range=(2000, 4000),
                tone="深度分析",
                style="逻辑严密",
                content_focus=["专业深度", "论证完整", "数据支持"],
                structure_requirements={
                    "title_style": "问题导向",
                    "paragraph_length": "长",
                    "image_ratio": "15%",
                    "need_reference": True
                },
                seo_requirements={
                    "keyword_density": 0.01,
                    "reference_required": True,
                    "internal_links": True,
                    "expert_citation": True
                }
            )
        }