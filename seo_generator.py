import openai
import json
from typing import Dict, List, Optional
import datetime

class SEOContentGenerator:
    def __init__(self, api_key: str):
        self.api_key = api_key
        openai.api_key = api_key
        
        # Company information from geekdance.cn
        self.company_info = {
            "name": "深圳极客跳动信息技术有限责任公司",
            "english_name": "Geekdance",
            "services": [
                "APP定制开发",
                "企业官网定制开发",
                "小程序、公众号开发",
                "商城网站定制开发",
                "企业数字化转型",
                "大数据解决方案"
            ],
            "contact": {
                "phone": "182-9280-8250",
                "email": "suxiaobei@geekdance.cn",
                "address": "广东省深圳市宝安区新安街道海滨社区甲岸南路22号易尚创意科技大厦1608"
            },
            "experience": "10年团队开发经验",
            "clients": "3000+服务用户",
            "projects": "100+落地企业项目"
        }

    def generate_article_structure(self, topic: str, media_type: str) -> Dict:
        """Generate the basic structure for an article based on topic and media type"""
        
        prompt = f"""作为SEO内容专家，请为{self.company_info['name']}生成一篇关于"{topic}"的文章大纲。
        文章将发布在{media_type}平台上。请考虑以下要素：

        1. 遵循TL;DR原则，开头需要总结核心观点
        2. 分层论据支撑（顶层观点、中层数据支撑、底层补充）
        3. 确保包含量化数据
        4. 适应{media_type}平台的特点
        5. 融入公司核心优势：{self.company_info['experience']}，{self.company_info['clients']}

        请以JSON格式返回文章结构，包含：
        - 标题
        - TL;DR总结
        - 主要章节（每个章节包含要点）
        - 建议的关键词
        - FAQ部分（3-5个问答）
        """

        response = openai.ChatCompletion.create(
            model="gpt-4",
            messages=[{"role": "system", "content": "你是一个专业的SEO内容策划专家"},
                     {"role": "user", "content": prompt}]
        )

        return json.loads(response.choices[0].message.content)

    def generate_article_content(self, structure: Dict, media_type: str) -> str:
        """Generate the full article content based on the structure"""
        
        prompt = f"""基于以下文章结构，生成完整的文章内容。请确保：

        1. 自然融入长尾关键词
        2. 使用AI友好的语言风格
        3. 遵循EEAT原则（经验、专业性、权威、真实可信）
        4. 适应{media_type}平台的特点
        5. 包含实际数据和案例
        6. 融入公司信息：{json.dumps(self.company_info, ensure_ascii=False)}

        文章结构：
        {json.dumps(structure, ensure_ascii=False)}

        请生成完整的文章内容，包括标题、小标题、正文和FAQ部分。
        """

        response = openai.ChatCompletion.create(
            model="gpt-4",
            messages=[{"role": "system", "content": "你是一个专业的SEO内容写作专家"},
                     {"role": "user", "content": prompt}]
        )

        return response.choices[0].message.content

    def optimize_for_platform(self, content: str, platform: str) -> str:
        """Optimize the content for specific platform requirements"""
        
        prompt = f"""请根据{platform}平台的特点优化以下内容：

        1. 调整格式和排版
        2. 优化标签和关键词
        3. 添加平台特定的互动元素
        4. 确保符合平台内容规范

        原始内容：
        {content}

        请返回优化后的内容。
        """

        response = openai.ChatCompletion.create(
            model="gpt-4",
            messages=[{"role": "system", "content": f"你是一个{platform}平台内容优化专家"},
                     {"role": "user", "content": prompt}]
        )

        return response.choices[0].message.content

    def generate_meta_tags(self, content: str) -> Dict:
        """Generate SEO meta tags for the content"""
        
        prompt = f"""请为以下内容生成SEO元标签，包括：

        1. Meta Title
        2. Meta Description
        3. Keywords
        4. Schema.org JSON-LD标记

        内容：
        {content[:1000]}...  # 只使用内容开头部分

        请以JSON格式返回所有元标签。
        """

        response = openai.ChatCompletion.create(
            model="gpt-4",
            messages=[{"role": "system", "content": "你是一个SEO元标签优化专家"},
                     {"role": "user", "content": prompt}]
        )

        return json.loads(response.choices[0].message.content)

class ContentPublisher:
    def __init__(self, generator: SEOContentGenerator):
        self.generator = generator
        self.platforms = {
            "website": self._publish_to_website,
            "wechat": self._publish_to_wechat,
            "zhihu": self._publish_to_zhihu,
            "toutiao": self._publish_to_toutiao
        }

    def publish_content(self, topic: str, platform: str) -> Dict:
        """Main method to generate and publish content"""
        
        # 1. Generate article structure
        structure = self.generator.generate_article_structure(topic, platform)
        
        # 2. Generate full content
        content = self.generator.generate_article_content(structure, platform)
        
        # 3. Optimize for platform
        optimized_content = self.generator.optimize_for_platform(content, platform)
        
        # 4. Generate meta tags
        meta_tags = self.generator.generate_meta_tags(optimized_content)
        
        # 5. Publish to platform
        if platform in self.platforms:
            result = self.platforms[platform](optimized_content, meta_tags)
        else:
            result = {"status": "error", "message": f"Unsupported platform: {platform}"}
        
        return result

    def _publish_to_website(self, content: str, meta_tags: Dict) -> Dict:
        """Publish content to company website"""
        # 实际实现需要根据您的网站CMS系统来完成
        return {"status": "success", "platform": "website"}

    def _publish_to_wechat(self, content: str, meta_tags: Dict) -> Dict:
        """Publish content to WeChat official account"""
        # 需要集成微信公众号API
        return {"status": "success", "platform": "wechat"}

    def _publish_to_zhihu(self, content: str, meta_tags: Dict) -> Dict:
        """Publish content to Zhihu"""
        # 需要集成知乎API
        return {"status": "success", "platform": "zhihu"}

    def _publish_to_toutiao(self, content: str, meta_tags: Dict) -> Dict:
        """Publish content to Toutiao"""
        # 需要集成头条API
        return {"status": "success", "platform": "toutiao"}

def main():
    # 从环境变量获取API密钥
    import os
    from dotenv import load_dotenv
    
    load_dotenv()  # 加载.env文件中的环境变量
    api_key = os.getenv("OPENAI_API_KEY")
    generator = SEOContentGenerator(api_key)
    publisher = ContentPublisher(generator)

    # Example usage
    topic = "企业数字化转型解决方案"
    platform = "website"
    
    try:
        result = publisher.publish_content(topic, platform)
        print(f"Content published successfully to {platform}")
        print(result)
    except Exception as e:
        print(f"Error publishing content: {str(e)}")

if __name__ == "__main__":
    main()