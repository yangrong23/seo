from openai import OpenAI
import json
from typing import Dict, Any, Optional, List
from database import User
import os
from dotenv import load_dotenv

load_dotenv()

class AIService:
    """AI服务类，支持OpenAI和DeepSeek"""
    
    def __init__(self, user: User):
        self.user = user
        # 使用用户配置的API密钥，如果没有则使用默认的DeepSeek密钥
        self.api_key = user.api_key if user.api_key else 'sk-6000e46ca9bb4ba4b1e9994db3db3c86'
        self.api_provider = user.api_provider if user.api_provider else 'deepseek'
        self.api_model = user.api_model if user.api_model else 'deepseek-chat'
        self.api_base_url = user.api_base_url if user.api_base_url else 'https://api.deepseek.com'
        
        # 根据提供商自动设置API端点
        if self.api_provider == 'deepseek' or (self.api_model and self.api_model.lower().startswith('deepseek')):
            self.api_base_url = 'https://api.deepseek.com'
            self.api_provider = 'deepseek'
        elif not self.api_base_url or self.api_base_url == 'https://api.openai.com/v1':
            if self.api_provider == 'openai':
                self.api_base_url = 'https://api.openai.com/v1'
            else:
                self.api_base_url = 'https://api.openai.com/v1'
        
        # 创建OpenAI客户端
        self.client = OpenAI(
            api_key=self.api_key,
            base_url=self.api_base_url
        )
    
    def _make_request(self, messages: List[Dict[str, str]], max_tokens: int = 2000, temperature: float = 0.7) -> str:
        """发送API请求"""
        if not self.api_key:
            raise ValueError("API密钥未配置")
        
        try:
            response = self.client.chat.completions.create(
                model=self.api_model,
                messages=messages,
                max_tokens=max_tokens,
                temperature=temperature,
                stream=False
            )
            
            return response.choices[0].message.content
        
        except Exception as e:
            raise Exception(f"API请求失败: {str(e)}")
    
    def generate_strategy(self, topic: str, platform: str, target_audience: str = None, keywords: str = None) -> str:
        """生成内容策略"""
        prompt = f"""请为以下主题生成一个详细的内容策略：

主题：{topic}
平台：{platform}
目标受众：{target_audience or '通用受众'}
关键词：{keywords or '无特定关键词'}

请包含以下内容：
1. 内容定位和目标
2. 目标受众分析
3. 内容结构建议
4. SEO优化策略
5. 传播和推广建议

请用中文回答，内容要专业且实用。"""
        
        messages = [
            {"role": "system", "content": "你是一个专业的内容策略专家，擅长为不同平台制定内容策略。"},
            {"role": "user", "content": prompt}
        ]
        
        return self._make_request(messages, max_tokens=1500)
    
    def generate_outline(self, topic: str, platform: str, article_type: str, word_count: int = 1500, keywords: str = None) -> str:
        """生成内容大纲"""
        prompt = f"""请为以下内容生成详细的大纲：

主题：{topic}
平台：{platform}
文章类型：{article_type}
目标字数：{word_count}字
关键词：{keywords or '无特定关键词'}

请生成一个结构清晰的大纲，包含：
1. 标题建议
2. 引言要点
3. 主体部分（3-5个主要段落）
4. 结论要点
5. SEO优化建议

请用中文回答，确保大纲逻辑清晰，适合{platform}平台的特点。"""
        
        messages = [
            {"role": "system", "content": "你是一个专业的内容编辑，擅长制作各种类型的内容大纲。"},
            {"role": "user", "content": prompt}
        ]
        
        return self._make_request(messages, max_tokens=1000)
    
    def generate_content(self, topic: str, platform: str, article_type: str, word_count: int = 1500, 
                        keywords: str = None, target_audience: str = None, special_requirements: str = None, 
                        style: str = "professional") -> str:
        """生成完整内容"""
        
        style_prompts = {
            "professional": "专业、权威的语调",
            "casual": "轻松、亲切的语调",
            "analytical": "分析性、数据驱动的语调",
            "concise": "简洁、直接的语调"
        }
        
        style_desc = style_prompts.get(style, "专业的语调")
        
        prompt = f"""请根据以下要求生成一篇完整的文章：

主题：{topic}
平台：{platform}
文章类型：{article_type}
目标字数：{word_count}字
关键词：{keywords or '无特定关键词'}
目标受众：{target_audience or '通用受众'}
写作风格：{style_desc}
特殊要求：{special_requirements or '无特殊要求'}

请生成一篇完整的文章，包含：
1. 吸引人的标题
2. 引人入胜的开头
3. 结构清晰的正文（包含小标题）
4. 有力的结尾
5. 自然融入关键词

要求：
- 内容原创且有价值
- 适合{platform}平台的特点
- 字数控制在{word_count}字左右
- 语言流畅，逻辑清晰
- 符合SEO优化标准

请用中文撰写。"""
        
        messages = [
            {"role": "system", "content": f"你是一个专业的内容创作者，擅长为{platform}平台创作{article_type}类型的内容。"},
            {"role": "user", "content": prompt}
        ]
        
        return self._make_request(messages, max_tokens=3000, temperature=0.8)
    
    def analyze_keywords(self, keywords: str, topic: str = None, platform: str = None) -> Dict[str, Any]:
        """分析关键词"""
        prompt = f"""请分析以下关键词的SEO价值和使用建议：

关键词：{keywords}
主题：{topic or '未指定'}
平台：{platform or '通用'}

请提供以下分析：
1. 关键词竞争度评估（高/中/低）
2. 搜索意图分析
3. 相关长尾关键词建议
4. 内容优化建议
5. 使用频率建议

请以JSON格式返回分析结果。"""
        
        messages = [
            {"role": "system", "content": "你是一个SEO专家，擅长关键词分析和优化建议。"},
            {"role": "user", "content": prompt}
        ]
        
        try:
            result = self._make_request(messages, max_tokens=1000)
            # 尝试解析JSON，如果失败则返回原始文本
            try:
                return json.loads(result)
            except json.JSONDecodeError:
                return {"analysis": result}
        except Exception as e:
            return {"error": str(e)}
    
    def analyze_seo(self, content: str, keywords: str = None) -> Dict[str, Any]:
        """SEO分析"""
        prompt = f"""请对以下内容进行SEO分析：

内容：{content[:1000]}...
目标关键词：{keywords or '未指定'}

请分析以下方面并给出评分（1-10分）：
1. 可读性评分
2. 关键词密度评分
3. 内容独特性评分
4. SEO优化评分
5. 互动潜力评分

同时提供具体的优化建议。

请以JSON格式返回分析结果，包含各项评分和建议。"""
        
        messages = [
            {"role": "system", "content": "你是一个SEO分析专家，擅长内容质量评估和优化建议。"},
            {"role": "user", "content": prompt}
        ]
        
        try:
            result = self._make_request(messages, max_tokens=1000)
            try:
                return json.loads(result)
            except json.JSONDecodeError:
                return {"analysis": result}
        except Exception as e:
            return {"error": str(e)}
    
    def optimize_content(self, content: str, optimization_type: str, target_keywords: str = None) -> str:
        """内容优化"""
        optimization_prompts = {
            "seo": "请优化以下内容的SEO效果，提高搜索引擎排名",
            "readability": "请优化以下内容的可读性，使其更易理解",
            "interaction": "请优化以下内容的互动性，提高用户参与度",
            "professional": "请优化以下内容的专业性，提升权威感"
        }
        
        optimization_desc = optimization_prompts.get(optimization_type, "请优化以下内容")
        
        prompt = f"""{optimization_desc}：

原始内容：{content}
目标关键词：{target_keywords or '无特定关键词'}

优化要求：
1. 保持原有内容的核心信息
2. 提升{optimization_type}方面的表现
3. 确保内容流畅自然
4. 适当融入关键词（如有）

请返回优化后的完整内容。"""
        
        messages = [
            {"role": "system", "content": f"你是一个内容优化专家，擅长{optimization_type}优化。"},
            {"role": "user", "content": prompt}
        ]
        
        return self._make_request(messages, max_tokens=3000)
    
    def test_connection(self) -> Dict[str, Any]:
        """测试API连接"""
        try:
            messages = [
                {"role": "user", "content": "请回复'连接成功'"}
            ]
            result = self._make_request(messages, max_tokens=10)
            return {"success": True, "message": "API连接正常", "response": result}
        except Exception as e:
            return {"success": False, "message": f"API连接失败: {str(e)}"}