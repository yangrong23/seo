from openai import OpenAI
import json
from typing import Dict, Any, Optional, List
from database import User
import os
from dotenv import load_dotenv
from platform_strategies import PlatformStrategies

load_dotenv()

class AIService:
    """AI服务类，支持OpenAI和DeepSeek"""
    
    def __init__(self, user: User):
        self.user = user
        # 使用用户配置的API密钥，如果没有则使用默认的GPT-4.1密钥
        self.api_key = user.api_key if user.api_key else 'sk-d5r3zt9PJPdtjFPz8e34E2Bd53114cC8A70f210d6e2c2918'
        self.api_provider = user.api_provider if user.api_provider else 'openai'
        self.api_model = user.api_model if user.api_model else 'gpt-4.1'
        self.api_base_url = user.api_base_url if user.api_base_url else 'https://api.aloongai.com'
        
        # 根据提供商自动设置API端点
        if self.api_provider == 'openai' or (self.api_model and self.api_model.lower().startswith('gpt')):
            self.api_base_url = 'https://api.aloongai.com/v1'
            self.api_provider = 'openai'
        elif self.api_provider == 'deepseek' or (self.api_model and self.api_model.lower().startswith('deepseek')):
            self.api_base_url = 'https://api.deepseek.com'
            self.api_provider = 'deepseek'
        else:
            self.api_base_url = 'https://api.aloongai.com/v1'
        
        # 创建OpenAI客户端
        self.client = OpenAI(
            api_key=self.api_key,
            base_url=self.api_base_url
        )
    
    def _make_request(self, messages: List[Dict[str, str]], max_tokens: int = 8000, temperature: float = 0.7) -> str:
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
        # 获取平台策略
        platform_strategy = PlatformStrategies.get_strategy(platform)
        platform_info = ""
        
        if platform_strategy:
            platform_info = f"""
=== {platform_strategy.name} 平台策略 ===
内容调性：{platform_strategy.content_tone}
表现形式：{platform_strategy.content_form}
用户偏好：{platform_strategy.user_preference}
软广建议：{platform_strategy.soft_ad_suggestions}
字数范围：{platform_strategy.word_count_range[0]}-{platform_strategy.word_count_range[1]}字
内容风格：{platform_strategy.content_style}
结构模板：{platform_strategy.structure_template}
SEO重点：{', '.join(platform_strategy.seo_focus)}
行动号召：{platform_strategy.cta_style}
标签策略：{platform_strategy.tag_strategy}
"""
        
        prompt = f"""作为深圳极客跳动信息技术有限责任公司的专业内容策略专家，请为以下主题制定详细的内容营销策略：

## 核心目标
我们产出的每一篇文章，都不仅仅是"推文"，而是一个能够持续通过搜索引擎带来潜在客户的"数字资产"。

## 公司背景信息
- 公司名称：深圳极客跳动信息技术有限责任公司
- 主营业务：软件开发、技术咨询、数字化转型解决方案
- 核心优势：专业的技术团队、丰富的项目经验、创新的解决方案
- 服务领域：企业软件开发、移动应用开发、系统集成、技术咨询
- 联系方式：电话182-9280-8250，邮箱suxiaobei@geekdance.cn
- 公司地址：广东省深圳市宝安区新安街道海滨社区甲岸南路22号易尚创意科技大厦1608

## 内容主题
主题：{topic}
目标平台：{platform}
目标受众：{target_audience or '企业决策者、技术负责人、项目管理者'}
核心关键词：{keywords or '软件开发、技术咨询、数字化转型'}

{platform_info}

## 内容策略框架

### 1. 核心用户画像 (User Persona) & 需求分析
**核心理念**: 我们为谁写？他们遇到了什么问题？

**执行清单**:
- **职位/角色**: 他们是CTO、技术负责人、项目经理，还是产品经理？
- **行业**: 他们属于金融、电商、制造，还是教育行业？
- **痛点/需求**: 他们是想"降低开发成本"、"提高系统稳定性"、"加快产品上线速度"，还是需要"特定的技术解决方案（如AI集成、大数据处理）"？
- **搜索行为**: 他们会用哪些关键词来搜索解决方案？（例如："企业级SaaS开发外包"、"电商系统架构设计"、"如何选择靠谱的软件开发公司"）

### 2. 关键词策略 (Keyword Strategy)
**核心理念**: 从"模糊的人"转向"精准的意图"。用户的搜索词直接反映了他的需求程度和阶段。

**关键词分类**:
- **信息类 (Informational)**: 用户在寻找信息和答案。（例如: "什么是微服务架构？"）-> 用于专业知识输出类文章
- **商业调查类 (Commercial Investigation)**: 用户在比较不同方案或服务。（例如: "A公司 vs B公司软件开发服务对比"）-> 用于测评/对比类文章
- **交易类 (Transactional)**: 用户有明确的购买或合作意向。（例如: "上海软件开发公司报价"、"预约软件开发需求评估"）-> 用于客户案例/服务介绍页

### 3. 内容定位与目标
**品牌定位**：
- 突出极客跳动作为专业软件开发公司的技术实力
- 强调"极客精神"：专业、创新、高效、可靠
- 体现公司价值观：技术驱动、客户至上、持续创新

**内容目标**：
- 建立技术权威形象，提升品牌认知度
- 展示公司专业能力和成功案例
- 吸引潜在客户，促进业务转化
- 提升在目标平台的行业影响力
- 创建可持续的"数字资产"，持续带来搜索流量

### 4. 内容结构策略
**基于平台结构模板的内容框架**：
- 开篇：痛点共鸣 + 专业洞察
- 主体：解决方案 + 技术优势 + 案例展示
- 结尾：价值总结 + 行动引导

**内容节奏安排**：
- 前30%：建立信任，展示专业能力
- 中40%：提供价值，展示解决方案
- 后30%：引导行动，促进转化

### 5. SEO优化策略
**关键词布局**：
- 主关键词：{keywords or '软件开发、技术咨询'}
- 长尾关键词：地域+行业+服务（如"深圳软件开发公司"、"企业数字化转型解决方案"）
- 相关关键词：技术栈、行业术语、解决方案类型

**基于平台SEO重点的优化方向**：
- 内容原创性和专业性
- 关键词自然融入，避免堆砌
- 结构化内容，提升可读性
- 内部链接和外部引用

**标签使用策略**：
- 技术标签：#软件开发 #技术咨询 #数字化转型
- 地域标签：#深圳科技 #广东软件
- 行业标签：#企业服务 #技术解决方案
- 品牌标签：#极客跳动 #GeekDance

### 6. 传播与推广策略
**基于平台用户偏好的传播策略**：
- 内容形式：图文结合、案例展示、技术分享
- 互动策略：专业评论、技术讨论、经验分享
- 传播节奏：定期发布、热点跟进、持续互动

**转化策略**：
- 提供免费技术咨询或方案评估
- 分享成功案例和客户见证
- 展示团队专业能力和项目经验
- 建立信任关系，引导深度合作

**行动号召设计**：
- 咨询类：免费技术咨询、方案评估
- 下载类：技术白皮书、案例集
- 联系类：预约面谈、电话咨询
- 关注类：关注公众号、加入技术社群

## 执行要点
1. 保持专业性和权威性，体现极客跳动的技术实力
2. 结合具体案例和数据，增强说服力
3. 突出公司核心优势和服务特色
4. 建立与目标受众的情感连接和信任关系
5. 设计清晰的转化路径和行动引导
6. 确保内容成为可持续的"数字资产"，持续带来搜索流量

请基于以上框架，为{platform}平台制定详细的内容策略，确保内容既符合平台调性，又能有效传达极客跳动的专业形象和价值主张，同时成为能够持续带来潜在客户的"数字资产"。"""
        
        messages = [
            {"role": "system", "content": f"你是一个专业的内容策略专家，特别擅长为{platform}平台制定符合平台调性的内容策略。"},
            {"role": "user", "content": prompt}
        ]
        
        return self._make_request(messages, max_tokens=6000)
    
    def generate_outline(self, topic: str, platform: str, article_type: str, word_count: int = 1500, keywords: str = None) -> str:
        """生成内容大纲"""
        # 获取平台策略
        platform_strategy = PlatformStrategies.get_strategy(platform)
        platform_info = ""
        
        if platform_strategy:
            platform_info = f"""
=== {platform_strategy.name} 平台策略 ===
内容调性：{platform_strategy.content_tone}
结构模板：{platform_strategy.structure_template}
内容风格：{platform_strategy.content_style}
SEO重点：{', '.join(platform_strategy.seo_focus)}
字数范围：{platform_strategy.word_count_range[0]}-{platform_strategy.word_count_range[1]}字
"""
        
        prompt = f"""作为深圳极客跳动信息技术有限责任公司的专业内容策划师，请为以下内容生成详细的大纲：

## 核心目标
我们产出的每一篇文章，都不仅仅是"推文"，而是一个能够持续通过搜索引擎带来潜在客户的"数字资产"。

## 公司背景
- 公司名称：深圳极客跳动信息技术有限责任公司
- 主营业务：软件开发、技术咨询、数字化转型解决方案
- 核心优势：专业的技术团队、丰富的项目经验、创新的解决方案
- 服务领域：企业软件开发、移动应用开发、系统集成、技术咨询

## 内容要求
主题：{topic}
目标平台：{platform}
文章类型：{article_type}
目标字数：{word_count}字
核心关键词：{keywords or '软件开发、技术咨询、数字化转型'}

{platform_info}

## SEO文章框架设计

### 1. 标题设计 (H1)
**标题要求**：
- 必须包含核心关键词，并以"如何体"、"指南"、"X种方法"等形式吸引点击
- 体现极客跳动的专业性和技术实力
- 符合{platform}平台的标题风格和调性
- 突出价值主张，吸引目标受众

**标题示例格式**：
- 《如何通过{topic}将业务效率提升50%？（附实践指南）》
- 《{topic}解决方案：极客跳动专业团队为您提供专业服务》

### 2. 摘要/引言 (Meta Description & Introduction)
**引言结构**：
- **直接点出目标读者面临的痛点 (Pain Point)**
- **简要预告本文将提供一个清晰的解决方案 (Solution)**
- **用数据或成果来描绘预期效果 (Result)，制造期待感**
- **信任建立：简要介绍极客跳动的专业背景**

### 3. 正文结构 (Body)

#### 场景一：自身专业输出 (Showcasing Expertise)
**适用文章类型**: 技术干货、行业洞察、问题解决指南

**(H2) 痛点深度剖析：为什么[某个问题]如此棘手？**
- 详细描述问题的表现、成因、以及它对业务造成的负面影响
- 这能引发读者的强烈共鸣

**(H2) 我们的解决方案：[极客跳动的技术/服务名称]核心原理与优势**
- 清晰、分点介绍极客跳动的解决方案
- 对于技术文章，可以适当加入代码片段、架构图
- 多使用列表、图表、粗体字，让技术内容更易于消化

**(H2) 实施路径与步骤 (Implementation Guide)**
- 提供一个简化的操作指南或实施步骤
- 展示极客跳动的专业性和条理性

**(H2) 达成效果：[客户A]或[理论上]可以实现的结果**
- 展示应用该方案后可以达成的具体效果
- 最好有量化数据（如：效率提升%、成本下降%、稳定性达到99.99%）

#### 场景二：客户案例 (Customer Case Study)
**适用文章类型**: 成功故事、合作历程

**(H2) 客户简介与挑战 (The Client & The Challenge)**
- 介绍客户的背景和他们当时最头疼的业务问题

**(H2) 寻找解决方案的历程 (The Search for a Solution)**
- 突出客户为什么最终选择了极客跳动（技术栈、响应速度、行业经验等）

**(H2) 合作与实施过程 (Collaboration & Implementation)**
- 详细描述合作的关键节点：需求沟通、方案设计、开发过程、测试上线等
- 突出极客跳动的专业性、沟通效率和服务态度

**(H2) 成果与影响 (The Results & The Impact)**
- 用数据、图表、客户引言 (Testimonial) 来强有力地展示合作带来的价值

#### 场景三：测评/对比 (Reviews & Comparisons)
**适用文章类型**: 产品/服务对比、技术选型分析

**(H2) 建立评价体系 (Evaluation Criteria)**
- 明确将从哪些维度进行对比，如：开发成本、上线周期、技术灵活性、后期维护、安全性等
- 这能体现极客跳动的专业和客观

**(H2) [方案A] 深度分析 (Pros & Cons)**
**(H2) [方案B] 深度分析 (Pros & Cons)**
**(H2) 横向对比表格 (Side-by-Side Comparison Table)**
- 创建一个清晰的表格，对所有评价维度的得分或表现进行总结

**(H2) 我们的建议：如何选择最适合你的方案？**
- 基于前面的分析，给出中肯的建议
- 巧妙地指出在何种情况下，选择极客跳动的方案是最佳选择

#### 场景四：平台/热点解读 (Platform/Hotspot Analysis)
**适用文章类型**: 行业趋势分析、热点事件解读

**(H2) 热点事件核心信息回顾**
**(H2) 关键趋势解读：[趋势1]、[趋势2]...**
**(H2) 寻找机遇：[这个趋势]为我们带来了什么新机会？**
- 分析在这个大趋势/大平台上，还存在哪些未被满足的需求或市场空白
- 自然地引出极客跳动的业务可以填补这些空白

**(H2) 极客跳动的布局与实践**
- 展示极客跳动已经在该领域进行的探索或取得的成果

### 4. 结论与行动号召 (Conclusion & CTA)
**结论要点**：
- 总结核心观点
- 重申极客跳动的专业能力和价值主张

**行动号召设计**：
- 咨询类："如果您也面临同样的问题，欢迎【联系我们进行一次免费的技术咨询】"
- 下载类："下载我们的【[相关技术]白皮书】"
- 联系类："想了解我们如何为您的业务带来类似的增长吗？【立即预约一次30分钟的免费咨询】"
- 关注类：关注极客跳动官方渠道

### 5. SEO优化建议
**关键词布局**：
- 主关键词：{keywords or '软件开发、技术咨询'}
- 长尾关键词：地域+行业+服务
- 相关关键词：技术栈、解决方案、服务类型

**内容优化**：
- 标题层级结构清晰（H1、H2、H3）
- 关键词自然融入，避免堆砌
- 内部链接和外部引用
- 图片ALT标签和结构化数据

**标签策略**：
- 技术标签：#软件开发 #技术咨询 #数字化转型
- 地域标签：#深圳科技 #广东软件
- 行业标签：#企业服务 #技术解决方案
- 品牌标签：#极客跳动 #GeekDance

## 执行要点
1. 突出极客跳动的专业性和技术实力
2. 结合具体案例和数据增强说服力
3. 体现公司的核心优势和服务特色
4. 设计清晰的转化路径和行动引导
5. 确保内容符合{platform}平台的调性和要求
6. 创建可持续的"数字资产"，持续带来搜索流量

请基于以上SEO文章框架，为{platform}平台生成详细的内容大纲，确保既体现极客跳动的专业形象，又符合平台的内容特点，同时成为能够持续带来潜在客户的"数字资产"。"""
        
        messages = [
            {"role": "system", "content": "你是一个专业的内容编辑，擅长制作各种类型的内容大纲。"},
            {"role": "user", "content": prompt}
        ]
        
        return self._make_request(messages, max_tokens=4000)
    
    def generate_content(self, topic: str, platform: str, article_type: str, word_count: int = 1500, 
                        keywords: str = None, target_audience: str = None, special_requirements: str = None, 
                        style: str = "professional") -> str:
        """生成完整内容"""
        
        # 获取平台策略
        platform_strategy = PlatformStrategies.get_strategy(platform)
        platform_info = ""
        
        if platform_strategy:
            platform_info = f"""
=== {platform_strategy.name} 平台策略 ===
内容调性：{platform_strategy.content_tone}
结构模板：{platform_strategy.structure_template}
内容风格：{platform_strategy.content_style}
SEO重点：{', '.join(platform_strategy.seo_focus)}
字数范围：{platform_strategy.word_count_range[0]}-{platform_strategy.word_count_range[1]}字
行动号召：{platform_strategy.cta_style}
标签策略：{platform_strategy.tag_strategy}
"""
        
        style_prompts = {
            "professional": "专业、权威的语调",
            "casual": "轻松、亲切的语调",
            "analytical": "分析性、数据驱动的语调",
            "concise": "简洁、直接的语调"
        }
        
        style_desc = style_prompts.get(style, "专业的语调")
        
        prompt = f"""作为深圳极客跳动信息技术有限责任公司的专业内容创作者，请根据以下要求生成一篇完整的文章：

## 核心目标
我们产出的每一篇文章，都不仅仅是"推文"，而是一个能够持续通过搜索引擎带来潜在客户的"数字资产"。

## 公司背景信息
- 公司名称：深圳极客跳动信息技术有限责任公司
- 主营业务：软件开发、技术咨询、数字化转型解决方案
- 核心优势：专业的技术团队、丰富的项目经验、创新的解决方案
- 服务领域：企业软件开发、移动应用开发、系统集成、技术咨询
- 联系方式：电话182-9280-8250，邮箱suxiaobei@geekdance.cn
- 公司地址：广东省深圳市宝安区新安街道海滨社区甲岸南路22号易尚创意科技大厦1608

## 内容要求
主题：{topic}
目标平台：{platform}
文章类型：{article_type}
目标字数：{word_count}字
核心关键词：{keywords or '软件开发、技术咨询、数字化转型'}
目标受众：{target_audience or '企业决策者、技术负责人、项目管理者'}
写作风格：{style_desc}
特殊要求：{special_requirements or '突出极客跳动的专业性和技术实力'}

{platform_info}

## SEO文章创作框架

### 1. 标题设计 (H1)
**标题要求**：
- 必须包含核心关键词，并以"如何体"、"指南"、"X种方法"等形式吸引点击
- 体现极客跳动的专业性和技术实力
- 符合{platform}平台的标题风格和调性
- 突出价值主张，吸引目标受众

**标题示例格式**：
- 《如何通过{topic}将业务效率提升50%？（附实践指南）》
- 《{topic}解决方案：极客跳动专业团队为您提供专业服务》

### 2. 摘要/引言 (Meta Description & Introduction)
**引言结构**：
- **直接点出目标读者面临的痛点 (Pain Point)**
- **简要预告本文将提供一个清晰的解决方案 (Solution)**
- **用数据或成果来描绘预期效果 (Result)，制造期待感**
- **信任建立：简要介绍极客跳动的专业背景**

### 3. 正文结构 (Body)

#### 场景一：自身专业输出 (Showcasing Expertise)
**适用文章类型**: 技术干货、行业洞察、问题解决指南

**(H2) 痛点深度剖析：为什么[某个问题]如此棘手？**
- 详细描述问题的表现、成因、以及它对业务造成的负面影响
- 这能引发读者的强烈共鸣

**(H2) 我们的解决方案：[极客跳动的技术/服务名称]核心原理与优势**
- 清晰、分点介绍极客跳动的解决方案
- 对于技术文章，可以适当加入代码片段、架构图
- 多使用列表、图表、粗体字，让技术内容更易于消化

**(H2) 实施路径与步骤 (Implementation Guide)**
- 提供一个简化的操作指南或实施步骤
- 展示极客跳动的专业性和条理性

**(H2) 达成效果：[客户A]或[理论上]可以实现的结果**
- 展示应用该方案后可以达成的具体效果
- 最好有量化数据（如：效率提升%、成本下降%、稳定性达到99.99%）

#### 场景二：客户案例 (Customer Case Study)
**适用文章类型**: 成功故事、合作历程

**(H2) 客户简介与挑战 (The Client & The Challenge)**
- 介绍客户的背景和他们当时最头疼的业务问题

**(H2) 寻找解决方案的历程 (The Search for a Solution)**
- 突出客户为什么最终选择了极客跳动（技术栈、响应速度、行业经验等）

**(H2) 合作与实施过程 (Collaboration & Implementation)**
- 详细描述合作的关键节点：需求沟通、方案设计、开发过程、测试上线等
- 突出极客跳动的专业性、沟通效率和服务态度

**(H2) 成果与影响 (The Results & The Impact)**
- 用数据、图表、客户引言 (Testimonial) 来强有力地展示合作带来的价值

#### 场景三：测评/对比 (Reviews & Comparisons)
**适用文章类型**: 产品/服务对比、技术选型分析

**(H2) 建立评价体系 (Evaluation Criteria)**
- 明确将从哪些维度进行对比，如：开发成本、上线周期、技术灵活性、后期维护、安全性等
- 这能体现极客跳动的专业和客观

**(H2) [方案A] 深度分析 (Pros & Cons)**
**(H2) [方案B] 深度分析 (Pros & Cons)**
**(H2) 横向对比表格 (Side-by-Side Comparison Table)**
- 创建一个清晰的表格，对所有评价维度的得分或表现进行总结

**(H2) 我们的建议：如何选择最适合你的方案？**
- 基于前面的分析，给出中肯的建议
- 巧妙地指出在何种情况下，选择极客跳动的方案是最佳选择

#### 场景四：平台/热点解读 (Platform/Hotspot Analysis)
**适用文章类型**: 行业趋势分析、热点事件解读

**(H2) 热点事件核心信息回顾**
**(H2) 关键趋势解读：[趋势1]、[趋势2]...**
**(H2) 寻找机遇：[这个趋势]为我们带来了什么新机会？**
- 分析在这个大趋势/大平台上，还存在哪些未被满足的需求或市场空白
- 自然地引出极客跳动的业务可以填补这些空白

**(H2) 极客跳动的布局与实践**
- 展示极客跳动已经在该领域进行的探索或取得的成果

### 4. 结论与行动号召 (Conclusion & CTA)
**结论要点**：
- 总结核心观点
- 重申极客跳动的专业能力和价值主张

**行动号召设计**：
- 咨询类："如果您也面临同样的问题，欢迎【联系我们进行一次免费的技术咨询】"
- 下载类："下载我们的【[相关技术]白皮书】"
- 联系类："想了解我们如何为您的业务带来类似的增长吗？【立即预约一次30分钟的免费咨询】"
- 关注类：关注极客跳动官方渠道

### 5. SEO和标签优化
**关键词布局**：
- 主关键词：{keywords or '软件开发、技术咨询'}
- 长尾关键词：地域+行业+服务
- 相关关键词：技术栈、解决方案、服务类型

**内容优化**：
- 标题层级结构清晰（H1、H2、H3）
- 关键词自然融入，避免堆砌
- 内部链接和外部引用
- 图片ALT标签和结构化数据

**标签策略**：
- 技术标签：#软件开发 #技术咨询 #数字化转型
- 地域标签：#深圳科技 #广东软件
- 行业标签：#企业服务 #技术解决方案
- 品牌标签：#极客跳动 #GeekDance

## 创作要点
1. **专业性**：体现极客跳动的技术实力和专业能力
2. **权威性**：展示公司的行业洞察和解决方案能力
3. **实用性**：提供具体的技术建议和解决方案
4. **可信度**：结合真实案例和数据增强说服力
5. **转化性**：设计清晰的转化路径和行动引导
6. **SEO优化**：确保内容成为可持续的"数字资产"

## 内容要求
- 内容原创且有价值，体现极客跳动的专业特色
- 严格按照{platform}平台的特点和要求
- 字数控制在{word_count}字左右
- 语言流畅，逻辑清晰，专业性强
- 符合平台SEO优化标准
- 体现平台特有的内容调性和风格
- 突出极客跳动的品牌形象和价值主张
- 创建可持续的"数字资产"，持续带来搜索流量

请基于以上SEO文章框架，为{platform}平台创作一篇完整的文章，确保既体现极客跳动的专业形象，又符合平台的内容特点，同时成为能够持续带来潜在客户的"数字资产"。"""
        
        messages = [
            {"role": "system", "content": f"你是一个专业的内容创作者，特别擅长为{platform}平台创作符合平台调性的{article_type}类型内容。"},
            {"role": "user", "content": prompt}
        ]
        
        return self._make_request(messages, max_tokens=4000, temperature=0.8)
    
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
            result = self._make_request(messages, max_tokens=2000)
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
            result = self._make_request(messages, max_tokens=2000)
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