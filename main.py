from content_generator import ContentGenerator
from typing import Dict, List
import json

class SEOContentService:
    def __init__(self, api_key: str):
        self.generator = ContentGenerator(api_key)
        
    def generate_article(
        self,
        topic: str,
        platform: str,
        article_type: str,
        specific_requirements: Dict = None
    ) -> Dict:
        """生成文章的主入口"""
        try:
            # 生成完整文章
            result = self.generator.generate_complete_article(
                topic=topic,
                platform=platform,
                article_type=article_type
            )
            
            # 如果有特定要求，进行额外修改
            if specific_requirements:
                modified_content = self.generator.modify_content(
                    content=result["content"],
                    modification_type=specific_requirements.get("type", "comprehensive"),
                    modification_scope=specific_requirements.get("scope", "full"),
                    platform=platform,
                    specific_requirements=specific_requirements
                )
                result["content"] = modified_content
                
                # 重新进行质量检查
                quality_report = self.generator.quality_checker.check_content(
                    modified_content,
                    platform,
                    result["outline"].get("keywords", [])
                )
                result["quality_report"] = quality_report
            
            return result
            
        except Exception as e:
            return {
                "error": str(e),
                "status": "failed"
            }

def main():
    # 从环境变量获取API密钥
    import os
    from dotenv import load_dotenv
    
    load_dotenv()  # 加载.env文件中的环境变量
    api_key = os.getenv("OPENAI_API_KEY")
    seo_service = SEOContentService(api_key)
    
    # 示例：为不同平台生成不同类型的文章
    platforms = ["xiaohongshu", "wechat", "weibo", "zhihu"]
    article_types = ["专业输出", "客户案例", "测评对比", "趋势分析"]
    
    for platform in platforms:
        for article_type in article_types:
            topic = "企业数字化转型解决方案"
            
            print(f"\n生成 {platform} 平台的 {article_type} 类型文章...")
            
            result = seo_service.generate_article(
                topic=topic,
                platform=platform,
                article_type=article_type,
                specific_requirements={
                    "type": "comprehensive",
                    "scope": "full",
                    "custom_requirements": {
                        "tone_adjustment": True,
                        "keyword_optimization": True
                    }
                }
            )
            
            if "error" not in result:
                print(f"文章生成成功！")
                print(f"质量评分：{result['quality_report']}")
            else:
                print(f"生成失败：{result['error']}")

if __name__ == "__main__":
    main()