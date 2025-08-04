from typing import Dict, List, Optional, Tuple
import openai
from platform_strategies import PlatformStrategies
import json

class ContentQualityChecker:
    """内容质量检查器"""
    
    @staticmethod
    def check_content(content: str, platform: str, keywords: List[str]) -> Dict:
        """检查内容质量并返回评分和建议"""
        prompt = f"""请对以下内容进行质量评估，返回JSON格式的评分和建议：
        1. 可读性评分 (0-100)
        2. 关键词密度分析
        3. 内容独特性评分 (0-100)
        4. SEO优化评分 (0-100)
        5. 互动潜力评分 (0-100)
        6. 具体改进建议

        目标平台: {platform}
        目标关键词: {', '.join(keywords)}
        
        内容:
        {content}
        """
        
        response = openai.ChatCompletion.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": "你是一个专业的内容质量分析专家"},
                {"role": "user", "content": prompt}
            ]
        )
        
        return json.loads(response.choices[0].message.content)

class ContentOptimizer:
    """内容优化器"""
    
    @staticmethod
    def optimize_content(
        content: str,
        quality_report: Dict,
        platform: str,
        optimization_type: str
    ) -> str:
        """根据质量报告优化内容"""
        prompt = f"""请根据以下质量报告优化内容，优化类型：{optimization_type}
        
        质量报告：
        {json.dumps(quality_report, ensure_ascii=False)}
        
        原始内容：
        {content}
        
        请返回优化后的内容。
        """
        
        response = openai.ChatCompletion.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": "你是一个专业的内容优化专家"},
                {"role": "user", "content": prompt}
            ]
        )
        
        return response.choices[0].message.content

class ContentGenerator:
    """内容生成器核心类"""
    
    def __init__(self, api_key: str):
        self.api_key = api_key
        openai.api_key = api_key
        self.platform_strategies = PlatformStrategies.get_strategies()
        self.quality_checker = ContentQualityChecker()
        self.optimizer = ContentOptimizer()
        
    def generate_content_strategy(
        self,
        topic: str,
        platform: str,
        article_type: str
    ) -> Dict:
        """生成内容策略"""
        platform_strategy = self.platform_strategies[platform]
        
        prompt = f"""请为以下主题生成详细的内容策略：
        
        主题：{topic}
        平台：{platform_strategy.name}
        文章类型：{article_type}
        
        要求：
        1. 目标受众分析
        2. 至少3个核心痛点
        3. 长尾关键词策略
        4. 独特内容角度
        5. 具体行动号召(CTA)
        6. 竞品分析
        7. 市场空白点分析
        
        平台特征：
        - 字数范围：{platform_strategy.word_count_range}
        - 文风：{platform_strategy.tone}
        - 风格：{platform_strategy.style}
        - 内容重点：{', '.join(platform_strategy.content_focus)}
        
        请以JSON格式返回策略方案。
        """
        
        response = openai.ChatCompletion.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": "你是一个专业的内容策略专家"},
                {"role": "user", "content": prompt}
            ]
        )
        
        return json.loads(response.choices[0].message.content)
    
    def generate_outline(
        self,
        strategy: Dict,
        platform: str
    ) -> Dict:
        """生成文章大纲"""
        platform_strategy = self.platform_strategies[platform]
        
        prompt = f"""基于以下内容策略生成详细的文章大纲：
        
        内容策略：
        {json.dumps(strategy, ensure_ascii=False)}
        
        平台要求：
        {json.dumps(platform_strategy.structure_requirements, ensure_ascii=False)}
        
        请生成包含以下内容的JSON格式大纲：
        1. 主标题和副标题
        2. 详细章节结构
        3. SEO元数据（标题、描述、关键词）
        4. 预计字数
        """
        
        response = openai.ChatCompletion.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": "你是一个专业的文章架构专家"},
                {"role": "user", "content": prompt}
            ]
        )
        
        return json.loads(response.choices[0].message.content)
    
    def generate_content(
        self,
        outline: Dict,
        platform: str
    ) -> str:
        """生成文章内容"""
        platform_strategy = self.platform_strategies[platform]
        
        prompt = f"""请根据以下大纲生成文章内容：
        
        大纲：
        {json.dumps(outline, ensure_ascii=False)}
        
        平台要求：
        - 平台：{platform_strategy.name}
        - 字数范围：{platform_strategy.word_count_range}
        - 文风：{platform_strategy.tone}
        - 风格：{platform_strategy.style}
        - 内容重点：{', '.join(platform_strategy.content_focus)}
        - 结构要求：{json.dumps(platform_strategy.structure_requirements, ensure_ascii=False)}
        - SEO要求：{json.dumps(platform_strategy.seo_requirements, ensure_ascii=False)}
        
        请生成完整的文章内容。
        """
        
        response = openai.ChatCompletion.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": "你是一个专业的内容创作专家"},
                {"role": "user", "content": prompt}
            ]
        )
        
        return response.choices[0].message.content
    
    def modify_content(
        self,
        content: str,
        modification_type: str,
        modification_scope: str,
        platform: str,
        specific_requirements: Dict = None
    ) -> str:
        """修改内容"""
        platform_strategy = self.platform_strategies[platform]
        
        prompt = f"""请根据以下要求修改内容：
        
        修改类型：{modification_type}
        修改范围：{modification_scope}
        平台要求：{json.dumps(platform_strategy.__dict__, ensure_ascii=False)}
        具体要求：{json.dumps(specific_requirements, ensure_ascii=False) if specific_requirements else "无"}
        
        原始内容：
        {content}
        
        请返回修改后的内容。
        """
        
        response = openai.ChatCompletion.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": "你是一个专业的内容编辑专家"},
                {"role": "user", "content": prompt}
            ]
        )
        
        return response.choices[0].message.content

    def generate_complete_article(
        self,
        topic: str,
        platform: str,
        article_type: str
    ) -> Dict:
        """生成完整文章的流程"""
        
        # 1. 生成内容策略
        strategy = self.generate_content_strategy(topic, platform, article_type)
        
        # 2. 生成文章大纲
        outline = self.generate_outline(strategy, platform)
        
        # 3. 生成初始内容
        initial_content = self.generate_content(outline, platform)
        
        # 4. 质量检查
        quality_report = self.quality_checker.check_content(
            initial_content,
            platform,
            outline.get("keywords", [])
        )
        
        # 5. 内容优化
        if quality_report["seo_score"] < 80 or quality_report["readability_score"] < 80:
            optimized_content = self.optimizer.optimize_content(
                initial_content,
                quality_report,
                platform,
                "comprehensive"
            )
        else:
            optimized_content = initial_content
        
        return {
            "strategy": strategy,
            "outline": outline,
            "content": optimized_content,
            "quality_report": quality_report,
            "meta_data": outline.get("seo_metadata", {})
        }