"""
HTMLテンプレート生成サービス
"""
import json
import re
import logging
from typing import Dict, Any
from datetime import datetime

logger = logging.getLogger(__name__)


class HTMLTemplateService:
    """HTMLテンプレート生成サービスクラス"""
    
    @staticmethod
    def parse_html_file(html_content: str) -> Dict[str, Any]:
        """
        HTMLファイルからskillMapDataを抽出
        
        Args:
            html_content: HTMLファイルの内容
        
        Returns:
            抽出されたSkillMapデータの辞書
        
        Raises:
            ValueError: HTMLが無効な場合、またはskillMapDataが見つからない場合
            Exception: パース中にエラーが発生した場合
        """
        try:
            if not html_content or not html_content.strip():
                raise ValueError('HTMLコンテンツが空です')
            
            # const skillMapData = {...}; を抽出
            # より柔軟なパターン：改行や空白を許容
            pattern = r'const\s+skillMapData\s*=\s*(\{[\s\S]*?\});'
            match = re.search(pattern, html_content)
            
            if not match:
                logger.warning("skillMapData not found in HTML")
                raise ValueError('HTMLファイルからskillMapDataが見つかりませんでした。正しいSkillMap HTMLファイルを選択してください。')
            
            json_str = match.group(1)
            
            # JavaScriptオブジェクトをJSONとしてパース
            try:
                data = json.loads(json_str)
                logger.info("Successfully parsed skillMapData from HTML")
                
                # 基本的な構造検証
                if not isinstance(data, dict):
                    raise ValueError('skillMapDataの形式が不正です')
                
                # 必須フィールドの確認
                if 'profile' not in data:
                    logger.warning("profile not found in skillMapData")
                    data['profile'] = {}
                
                if 'skills' not in data:
                    logger.warning("skills not found in skillMapData")
                    data['skills'] = []
                
                if 'experiences' not in data:
                    logger.warning("experiences not found in skillMapData")
                    data['experiences'] = []
                
                return data
                
            except json.JSONDecodeError as e:
                logger.error(f"JSON parsing failed: {str(e)}")
                raise ValueError(f'skillMapDataのJSON解析に失敗しました: {str(e)}')
            
        except ValueError as e:
            raise
        except Exception as e:
            logger.error(f"HTML parsing failed: {str(e)}")
            raise Exception(f'HTMLファイルの解析中にエラーが発生しました: {str(e)}')
    
    @staticmethod
    def generate_skill_profile_html(user_data: Dict[str, Any]) -> str:
        """
        ユーザーデータからスキルプロフィールHTMLを生成
        
        Args:
            user_data: ユーザーのスキル・経験データ
        
        Returns:
            生成されたHTMLコンテンツ
        
        Raises:
            ValueError: データが無効な場合
            Exception: HTML生成でエラーが発生した場合
        """
        try:
            # データの基本検証
            HTMLTemplateService._validate_user_data(user_data)
            
            # HTMLテンプレートを生成
            html_content = HTMLTemplateService._build_html_template(user_data)
            
            logger.info(f"HTML profile generated successfully for user: {user_data.get('profile', {}).get('name', 'Unknown')}")
            return html_content
            
        except ValueError as e:
            logger.warning(f"Validation error in HTML generation: {str(e)}")
            raise
        except Exception as e:
            logger.error(f"HTML generation failed: {str(e)}")
            raise Exception(f'HTMLプロフィール生成中にエラーが発生しました: {str(e)}')
    
    @staticmethod
    def _validate_user_data(data: Dict[str, Any]) -> None:
        """
        ユーザーデータを検証
        
        Args:
            data: 検証するデータ
        
        Raises:
            ValueError: データが無効な場合
        """
        if not isinstance(data, dict):
            raise ValueError('ユーザーデータは辞書形式である必要があります')
        
        # プロフィール情報の検証
        profile = data.get('profile', {})
        if not isinstance(profile, dict):
            raise ValueError('プロフィール情報が無効です')
        
        required_profile_fields = ['name', 'title', 'email']
        for field in required_profile_fields:
            if not profile.get(field):
                raise ValueError(f'プロフィールの{field}は必須です')
        
        # スキル情報の検証
        skills = data.get('skills', [])
        if not isinstance(skills, list):
            raise ValueError('スキル情報は配列形式である必要があります')
        
        # 経験情報の検証
        experiences = data.get('experiences', [])
        if not isinstance(experiences, list):
            raise ValueError('経験情報は配列形式である必要があります')
        
        # 経験の期間フィールドの検証（警告のみ、エラーにはしない）
        for idx, exp in enumerate(experiences):
            if isinstance(exp, dict):
                # 新形式（periodStart, periodEnd）と旧形式（period）の両方をサポート
                has_new_format = 'periodStart' in exp or 'periodEnd' in exp
                has_old_format = 'period' in exp
                
                if not has_new_format and not has_old_format:
                    logger.warning(f"Experience {idx} has no period information")
        
        logger.info("User data validation passed")
    
    @staticmethod
    def _build_html_template(user_data: Dict[str, Any]) -> str:
        """
        HTMLテンプレートを構築
        
        Args:
            user_data: ユーザーデータ
        
        Returns:
            完成したHTMLコンテンツ
        """
        # データをJavaScript用にシリアライズ
        skill_map_data_json = json.dumps(user_data, ensure_ascii=False, indent=2)
        
        # プロフィール情報を取得
        profile = user_data.get('profile', {})
        name = profile.get('name', 'Unknown User')
        title = profile.get('title', 'Professional')
        email = profile.get('email', 'contact@example.com')
        summary = profile.get('summary', 'プロフェッショナルなスキルプロフィール')
        
        # 統計情報を計算
        skills = user_data.get('skills', [])
        experiences = user_data.get('experiences', [])
        
        # エキスパートスキル数（レベル4-5のスキル）
        expert_skills = len([s for s in skills if s.get('level', 0) >= 4])
        
        # スキルカテゴリ数（スキルが存在するカテゴリの数）
        skill_categories = len(set(s.get('category', '') for s in skills if s.get('category', '')))
        
        # プロジェクト数
        total_projects = len(experiences)
        
        # HTMLテンプレートを生成
        html_template = f'''<!DOCTYPE html>
<html lang="ja">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{name} - Interactive SkillMap</title>
  <style>
    * {{
      margin: 0;
      padding: 0;
      box-sizing: border-box;
    }}
    
    body {{
      font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Hiragino Sans', sans-serif;
      background: #F4EADE;
      min-height: 100vh;
      padding: 20px;
      color: #333;
    }}
    
    .container {{
      max-width: 1400px;
      margin: 0 auto;
    }}
    
    .header {{
      background: white;
      border-radius: 20px;
      padding: 40px;
      margin-bottom: 30px;
      box-shadow: 0 20px 60px rgba(0,0,0,0.3);
      text-align: center;
      animation: slideDown 0.6s ease-out;
    }}
    
    @keyframes slideDown {{
      from {{ transform: translateY(-50px); opacity: 0; }}
      to {{ transform: translateY(0); opacity: 1; }}
    }}
    
    .header h1 {{
      font-size: 42px;
      color: #333;
      margin-bottom: 10px;
    }}
    
    .header .title {{
      font-size: 20px;
      color: #2988BC;
      margin-bottom: 20px;
    }}
    
    .header .contact {{
      font-size: 16px;
      color: #666;
    }}
    
    .tabs {{
      display: flex;
      gap: 10px;
      margin-bottom: 30px;
      background: white;
      padding: 10px;
      border-radius: 15px;
      box-shadow: 0 10px 30px rgba(0,0,0,0.2);
      overflow-x: auto;
    }}
    
    .tab {{
      padding: 15px 30px;
      background: transparent;
      border: none;
      cursor: pointer;
      font-size: 16px;
      color: #666;
      border-radius: 10px;
      transition: all 0.3s;
      white-space: nowrap;
      font-weight: 500;
    }}
    
    .tab.active {{
      background: #2988BC;
      color: white;
      box-shadow: 0 4px 15px rgba(41, 136, 188, 0.4);
    }}
    
    .tab:hover:not(.active) {{
      background: #f0f0f0;
    }}
    
    .content {{
      background: white;
      border-radius: 20px;
      padding: 40px;
      box-shadow: 0 20px 60px rgba(0,0,0,0.3);
      animation: fadeIn 0.5s ease-out;
    }}
    
    @keyframes fadeIn {{
      from {{ opacity: 0; transform: translateY(20px); }}
      to {{ opacity: 1; transform: translateY(0); }}
    }}
    
    .tab-content {{
      display: none;
    }}
    
    .tab-content.active {{
      display: block;
    }}
    
    /* レーダーチャート */
    .radar-container {{
      display: flex;
      justify-content: center;
      margin: 40px 0;
    }}
    
    canvas {{
      max-width: 100%;
      height: auto;
    }}
    
    /* スキルカテゴリ */
    .skill-categories {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
      gap: 30px;
      margin-top: 30px;
    }}
    
    .skill-category {{
      background: #f8f9fa;
      border-radius: 15px;
      padding: 25px;
      transition: all 0.3s;
      border: 2px solid transparent;
    }}
    
    .skill-category:hover {{
      transform: translateY(-5px);
      box-shadow: 0 10px 30px rgba(0,0,0,0.1);
      border-color: #2988BC;
    }}
    
    .skill-category h3 {{
      color: #2988BC;
      margin-bottom: 20px;
      font-size: 20px;
      display: flex;
      align-items: center;
      gap: 10px;
    }}
    
    .skill-item {{
      background: white;
      padding: 15px;
      border-radius: 10px;
      margin-bottom: 12px;
      cursor: pointer;
      transition: all 0.3s;
      border-left: 4px solid #2988BC;
    }}
    
    .skill-item:hover {{
      transform: translateX(5px);
      box-shadow: 0 5px 15px rgba(0,0,0,0.1);
    }}
    
    .skill-item-header {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 8px;
    }}
    
    .skill-name {{
      font-weight: 600;
      font-size: 16px;
      color: #333;
    }}
    
    .skill-level {{
      color: #ffc107;
      font-size: 18px;
    }}
    
    .skill-years {{
      font-size: 14px;
      color: #666;
    }}
    
    .skill-tags {{
      display: flex;
      flex-wrap: wrap;
      gap: 6px;
      margin-top: 8px;
    }}
    
    .tag {{
      background: #e3f2fd;
      color: #1976d2;
      padding: 4px 12px;
      border-radius: 12px;
      font-size: 12px;
      font-weight: 500;
    }}
    
    /* 経験セクション */
    .experience-timeline {{
      position: relative;
      padding-left: 40px;
    }}
    
    .experience-timeline::before {{
      content: '';
      position: absolute;
      left: 0;
      top: 0;
      bottom: 0;
      width: 3px;
      background: #ED8C72;
    }}
    
    .experience-item {{
      position: relative;
      margin-bottom: 40px;
      padding-left: 30px;
    }}
    
    .experience-item::before {{
      content: '';
      position: absolute;
      left: -50px;
      top: 5px;
      width: 16px;
      height: 16px;
      border-radius: 50%;
      background: #ED8C72;
      border: 4px solid white;
      box-shadow: 0 0 0 3px #ED8C72;
    }}
    
    .experience-header {{
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      margin-bottom: 15px;
      flex-wrap: wrap;
      gap: 10px;
    }}
    
    .experience-title {{
      font-size: 20px;
      font-weight: 600;
      color: #333;
    }}
    
    .experience-period {{
      background: #2988BC;
      color: white;
      padding: 6px 16px;
      border-radius: 20px;
      font-size: 14px;
      font-weight: 500;
    }}
    
    .experience-organization {{
      font-size: 16px;
      color: #2988BC;
      margin-bottom: 12px;
      font-weight: 500;
    }}
    
    .experience-description {{
      color: #666;
      line-height: 1.7;
      margin-bottom: 15px;
    }}
    
    /* モーダル */
    .modal {{
      display: none;
      position: fixed;
      top: 0;
      left: 0;
      right: 0;
      bottom: 0;
      background: rgba(0,0,0,0.8);
      z-index: 1000;
      align-items: center;
      justify-content: center;
      padding: 20px;
    }}
    
    .modal.show {{
      display: flex;
      animation: fadeIn 0.3s;
    }}
    
    .modal-content {{
      background: white;
      border-radius: 20px;
      padding: 40px;
      max-width: 600px;
      max-height: 80vh;
      overflow-y: auto;
      position: relative;
      animation: slideUp 0.3s;
    }}
    
    @keyframes slideUp {{
      from {{ transform: translateY(50px); opacity: 0; }}
      to {{ transform: translateY(0); opacity: 1; }}
    }}
    
    .close-modal {{
      position: absolute;
      top: 20px;
      right: 20px;
      font-size: 28px;
      cursor: pointer;
      color: #999;
      background: none;
      border: none;
      width: 40px;
      height: 40px;
      border-radius: 50%;
      display: flex;
      align-items: center;
      justify-content: center;
      transition: all 0.3s;
    }}
    
    .close-modal:hover {{
      background: #f0f0f0;
      color: #333;
    }}
    
    /* フィルター */
    .filter-section {{
      margin-bottom: 30px;
    }}
    
    .filter-buttons {{
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
    }}
    
    .filter-btn {{
      padding: 10px 20px;
      border: 2px solid #2988BC;
      background: white;
      color: #2988BC;
      border-radius: 25px;
      cursor: pointer;
      transition: all 0.3s;
      font-size: 14px;
      font-weight: 500;
    }}
    
    .filter-btn:hover {{
      background: #f0f0f0;
    }}
    
    .filter-btn.active {{
      background: #2988BC;
      color: white;
    }}
    
    /* サマリーカード */
    .summary-cards {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
      gap: 20px;
      margin-bottom: 40px;
    }}
    
    .summary-card {{
      background: #2988BC;
      color: white;
      padding: 25px;
      border-radius: 15px;
      text-align: center;
      box-shadow: 0 10px 30px rgba(41, 136, 188, 0.3);
    }}
    
    .summary-card .number {{
      font-size: 36px;
      font-weight: 700;
      margin-bottom: 8px;
    }}
    
    .summary-card .label {{
      font-size: 14px;
      opacity: 0.9;
    }}
    
    /* 生成情報 */
    .generation-info {{
      margin-top: 40px;
      padding: 20px;
      background: #f8f9fa;
      border-radius: 10px;
      border-left: 4px solid #2988BC;
      font-size: 14px;
      color: #666;
    }}
    
    /* レスポンシブ */
    @media (max-width: 768px) {{
      .header h1 {{
        font-size: 28px;
      }}
      
      .tabs {{
        flex-direction: column;
      }}
      
      .tab {{
        width: 100%;
      }}
      
      .skill-categories {{
        grid-template-columns: 1fr;
      }}
      
      .experience-timeline {{
        padding-left: 30px;
      }}
      
      .experience-item {{
        padding-left: 20px;
      }}
    }}
    
    /* 印刷用スタイル */
    @media print {{
      body {{
        background: white;
        padding: 0;
      }}
      
      .tabs {{
        display: none;
      }}
      
      .tab-content {{
        display: block !important;
        page-break-after: always;
      }}
      
      .modal {{
        display: none !important;
      }}
      
      .generation-info {{
        display: none;
      }}
    }}
  </style>
</head>
<body>
  <div class="container">
    <!-- ヘッダー -->
    <div class="header">
      <h1 id="profile-name">{name}</h1>
      <div class="title" id="profile-title">{title}</div>
      <div class="contact" id="profile-email">{email}</div>
      <div class="contact" id="profile-summary" style="margin-top: 15px; color: #666; line-height: 1.6; font-size: 15px;">
        {summary}
      </div>
    </div>
    
    <!-- タブナビゲーション -->
    <div class="tabs">
      <button class="tab active" onclick="showTab('overview')">📊 概要</button>
      <button class="tab" onclick="showTab('skills')">🎯 スキル詳細</button>
      <button class="tab" onclick="showTab('experience')">💼 経験</button>
    </div>
    
    <!-- コンテンツ -->
    <div class="content">
      <!-- 概要タブ -->
      <div id="tab-overview" class="tab-content active">
        <div class="summary-cards">
          <div class="summary-card">
            <div class="number">{expert_skills}</div>
            <div class="label">エキスパートスキル</div>
            <div class="sublabel" style="font-size: 12px; margin-top: 4px; opacity: 0.8;">(レベル4-5)</div>
          </div>
          <div class="summary-card">
            <div class="number">{skill_categories}</div>
            <div class="label">スキルカテゴリ</div>
            <div class="sublabel" style="font-size: 12px; margin-top: 4px; opacity: 0.8;">領域</div>
          </div>
          <div class="summary-card">
            <div class="number">{total_projects}</div>
            <div class="label">プロジェクト</div>
            <div class="sublabel" style="font-size: 12px; margin-top: 4px; opacity: 0.8;">件</div>
          </div>
        </div>
        
        <h2 style="margin-bottom: 20px; color: #2988BC;">スキルレーダー</h2>
        <div class="radar-container">
          <canvas id="radar-chart" width="500" height="500"></canvas>
        </div>
        
        <h2 style="margin: 40px 0 20px; color: #2988BC;">トップスキル</h2>
        <div class="skill-categories" id="top-skills">
          <!-- JavaScript で動的に生成 -->
        </div>
      </div>
      
      <!-- スキル詳細タブ -->
      <div id="tab-skills" class="tab-content">
        <div class="filter-section">
          <h3 style="margin-bottom: 15px; color: #2988BC;">カテゴリで絞り込み</h3>
          <div class="filter-buttons">
            <button class="filter-btn active" onclick="filterSkills('all')">すべて</button>
            <button class="filter-btn" onclick="filterSkills('プログラミング言語')">プログラミング言語</button>
            <button class="filter-btn" onclick="filterSkills('フレームワーク・ライブラリ')">フレームワーク・ライブラリ</button>
            <button class="filter-btn" onclick="filterSkills('ツール・その他')">ツール・その他</button>
            <button class="filter-btn" onclick="filterSkills('クラウド・インフラ')">クラウド・インフラ</button>
            <button class="filter-btn" onclick="filterSkills('ソフトスキル')">ソフトスキル</button>
            <button class="filter-btn" onclick="filterSkills('言語能力')">言語能力</button>
          </div>
        </div>
        
        <div class="skill-categories" id="all-skills">
          <!-- JavaScript で動的に生成 -->
        </div>
      </div>
      
      <!-- 経験タブ -->
      <div id="tab-experience" class="tab-content">
        <h2 style="margin-bottom: 30px; color: #2988BC;">経験タイムライン</h2>
        <div class="experience-timeline" id="experience-timeline">
          <!-- JavaScript で動的に生成 -->
        </div>
      </div>
      
      <!-- 生成情報 -->
      <div class="generation-info">
        <strong>📄 このプロフィールについて</strong><br>
        生成日時: {datetime.now().strftime("%Y年%m月%d日 %H:%M:%S")}<br>
        このインタラクティブなスキルプロフィールは、SkillMap APIによって自動生成されました。
      </div>
    </div>
  </div>
  
  <!-- モーダル -->
  <div class="modal" id="skill-modal">
    <div class="modal-content">
      <button class="close-modal" onclick="closeModal()">&times;</button>
      <div id="modal-body"></div>
    </div>
  </div>
  
  <script>
    // カテゴリ定義（固定）
    const SKILL_CATEGORIES = [
      {{ id: 'プログラミング言語', name: 'プログラミング言語', color: '#3B82F6' }},
      {{ id: 'フレームワーク・ライブラリ', name: 'フレームワーク・ライブラリ', color: '#8B5CF6' }},
      {{ id: 'ツール・その他', name: 'ツール・その他', color: '#F59E0B' }},
      {{ id: 'クラウド・インフラ', name: 'クラウド・インフラ', color: '#10B981' }},
      {{ id: 'ソフトスキル', name: 'ソフトスキル', color: '#EC4899' }},
      {{ id: '言語能力', name: '言語能力', color: '#06B6D4' }}
    ];
    
    // データ定義（フロントエンドから送信されるJSON形式）
    const skillMapData = {skill_map_data_json};
    
    // タブ切り替え
    function showTab(tabName) {{
      document.querySelectorAll('.tab').forEach(t => t.classList.remove('active'));
      document.querySelectorAll('.tab-content').forEach(t => t.classList.remove('active'));
      
      event.target.classList.add('active');
      document.getElementById(`tab-${{tabName}}`).classList.add('active');
      
      if (tabName === 'skills') {{
        renderAllSkills();
      }} else if (tabName === 'experience') {{
        renderExperiences();
      }}
    }}
    
    // レーダーチャート描画
    function drawRadarChart() {{
      const canvas = document.getElementById('radar-chart');
      const ctx = canvas.getContext('2d');
      const centerX = canvas.width / 2;
      const centerY = canvas.height / 2;
      const radius = 180;
      
      // カテゴリごとの平均レベルを計算
      const categoryLevels = SKILL_CATEGORIES.map(cat => {{
        const catSkills = skillMapData.skills.filter(s => s.category === cat.id);
        const avgLevel = catSkills.length > 0 
          ? catSkills.reduce((sum, s) => sum + s.level, 0) / catSkills.length 
          : 0;
        return {{ 
          name: cat.name, 
          level: avgLevel, 
          color: cat.color 
        }};
      }});
      
      const angleStep = (Math.PI * 2) / categoryLevels.length;
      
      // 背景の円を描画
      ctx.strokeStyle = '#e0e0e0';
      ctx.lineWidth = 1;
      for (let i = 1; i <= 5; i++) {{
        ctx.beginPath();
        ctx.arc(centerX, centerY, (radius / 5) * i, 0, Math.PI * 2);
        ctx.stroke();
        
        // レベル表示
        ctx.fillStyle = '#999';
        ctx.font = '12px sans-serif';
        ctx.fillText(i.toString(), centerX + 5, centerY - (radius / 5) * i + 5);
      }}
      
      // 軸を描画
      ctx.strokeStyle = '#ccc';
      ctx.lineWidth = 1;
      categoryLevels.forEach((cat, i) => {{
        const angle = angleStep * i - Math.PI / 2;
        const x = centerX + Math.cos(angle) * radius;
        const y = centerY + Math.sin(angle) * radius;
        
        ctx.beginPath();
        ctx.moveTo(centerX, centerY);
        ctx.lineTo(x, y);
        ctx.stroke();
        
        // ラベル
        ctx.fillStyle = '#333';
        ctx.font = 'bold 14px sans-serif';
        ctx.textAlign = 'center';
        ctx.textBaseline = 'middle';
        
        const labelDistance = radius + 30;
        const labelX = centerX + Math.cos(angle) * labelDistance;
        const labelY = centerY + Math.sin(angle) * labelDistance;
        
        // 長いラベルを改行
        const words = cat.name.split('・');
        if (words.length > 1) {{
          ctx.fillText(words[0], labelX, labelY - 8);
          ctx.fillText(words[1], labelX, labelY + 8);
        }} else {{
          ctx.fillText(cat.name, labelX, labelY);
        }}
      }});
      
      // データをプロット（アニメーション用）
      let progress = 0;
      const animate = () => {{
        if (progress < 1) {{
          progress += 0.02;
          
          // クリア（データ部分のみ）
          ctx.clearRect(0, 0, canvas.width, canvas.height);
          
          // 背景を再描画
          ctx.strokeStyle = '#e0e0e0';
          ctx.lineWidth = 1;
          for (let i = 1; i <= 5; i++) {{
            ctx.beginPath();
            ctx.arc(centerX, centerY, (radius / 5) * i, 0, Math.PI * 2);
            ctx.stroke();
            
            ctx.fillStyle = '#999';
            ctx.font = '12px sans-serif';
            ctx.fillText(i.toString(), centerX + 5, centerY - (radius / 5) * i + 5);
          }}
          
          ctx.strokeStyle = '#ccc';
          categoryLevels.forEach((cat, i) => {{
            const angle = angleStep * i - Math.PI / 2;
            const x = centerX + Math.cos(angle) * radius;
            const y = centerY + Math.sin(angle) * radius;
            
            ctx.beginPath();
            ctx.moveTo(centerX, centerY);
            ctx.lineTo(x, y);
            ctx.stroke();
            
            ctx.fillStyle = '#333';
            ctx.font = 'bold 14px sans-serif';
            ctx.textAlign = 'center';
            ctx.textBaseline = 'middle';
            
            const labelDistance = radius + 30;
            const labelX = centerX + Math.cos(angle) * labelDistance;
            const labelY = centerY + Math.sin(angle) * labelDistance;
            
            const words = cat.name.split('・');
            if (words.length > 1) {{
              ctx.fillText(words[0], labelX, labelY - 8);
              ctx.fillText(words[1], labelX, labelY + 8);
            }} else {{
              ctx.fillText(cat.name, labelX, labelY);
            }}
          }});
          
          // データプロット
          ctx.beginPath();
          ctx.strokeStyle = '#ED8C72';
          ctx.lineWidth = 3;
          ctx.fillStyle = 'rgba(237, 140, 114, 0.2)';
          
          categoryLevels.forEach((cat, i) => {{
            const angle = angleStep * i - Math.PI / 2;
            const distance = ((cat.level / 5) * radius) * progress;
            const x = centerX + Math.cos(angle) * distance;
            const y = centerY + Math.sin(angle) * distance;
            
            if (i === 0) {{
              ctx.moveTo(x, y);
            }} else {{
              ctx.lineTo(x, y);
            }}
          }});
          
          ctx.closePath();
          ctx.stroke();
          ctx.fill();
          
          // ポイントを描画
          categoryLevels.forEach((cat, i) => {{
            const angle = angleStep * i - Math.PI / 2;
            const distance = ((cat.level / 5) * radius) * progress;
            const x = centerX + Math.cos(angle) * distance;
            const y = centerY + Math.sin(angle) * distance;
            
            ctx.beginPath();
            ctx.arc(x, y, 6, 0, Math.PI * 2);
            ctx.fillStyle = '#ED8C72';
            ctx.fill();
            ctx.strokeStyle = 'white';
            ctx.lineWidth = 2;
            ctx.stroke();
          }});
          
          requestAnimationFrame(animate);
        }}
      }};
      
      animate();
    }}
    
    // トップスキルを表示（概要タブ用 - 主要カテゴリのみ表示）
    function renderTopSkills() {{
      const container = document.getElementById('top-skills');
      container.innerHTML = '';
      
      // 概要タブで表示する主要カテゴリを限定（最大3つ）
      const topCategories = [
        'プログラミング言語',
        'フレームワーク・ライブラリ', 
        '言語能力'
      ];
      
      // 各カテゴリでスキルがあるもののみ表示
      topCategories.forEach(categoryId => {{
        const category = SKILL_CATEGORIES.find(cat => cat.id === categoryId);
        if (!category) return;
        
        const categorySkills = skillMapData.skills
          .filter(s => s.category === category.id)
          .sort((a, b) => b.level - a.level)
          .slice(0, 2); // 各カテゴリ最大2つまで
        
        if (categorySkills.length === 0) return;
        
        const categoryDiv = document.createElement('div');
        categoryDiv.className = 'skill-category';
        
        const icon = {{
          'プログラミング言語': '💻',
          'フレームワーク・ライブラリ': '🎨',
          'ツール・その他': '🔧',
          'クラウド・インフラ': '☁️',
          'ソフトスキル': '🤝',
          '言語能力': '🌐'
        }}[category.id] || '📦';
        
        categoryDiv.innerHTML = `
          <h3>${{icon}} ${{category.name}}</h3>
          ${{categorySkills.map(skill => `
            <div class="skill-item" onclick="showSkillDetail('${{skill.name}}')">
              <div class="skill-item-header">
                <span class="skill-name">${{skill.name}}</span>
                <span class="skill-level">${{'★'.repeat(skill.level) + '☆'.repeat(5 - skill.level)}}</span>
              </div>
              <div class="skill-years">${{skill.years}}年の経験</div>
              ${{skill.tags && skill.tags.length > 0 ? `
                <div class="skill-tags">
                  ${{skill.tags.map(tag => `<span class="tag">${{tag}}</span>`).join('')}}
                </div>
              ` : ''}}
            </div>
          `).join('')}}
        `;
        
        container.appendChild(categoryDiv);
      }});
      
      // もしメインカテゴリにスキルがない場合は、他のカテゴリから補完
      if (container.children.length < 2) {{
        const remainingCategories = SKILL_CATEGORIES.filter(cat => 
          !topCategories.includes(cat.id)
        );
        
        remainingCategories.forEach(category => {{
          if (container.children.length >= 3) return; // 最大3カテゴリまで
          
          const categorySkills = skillMapData.skills
            .filter(s => s.category === category.id)
            .sort((a, b) => b.level - a.level)
            .slice(0, 2);
          
          if (categorySkills.length === 0) return;
          
          const categoryDiv = document.createElement('div');
          categoryDiv.className = 'skill-category';
          
          const icon = {{
            'プログラミング言語': '💻',
            'フレームワーク・ライブラリ': '🎨',
            'ツール・その他': '🔧',
            'クラウド・インフラ': '☁️',
            'ソフトスキル': '🤝',
            '言語能力': '🌐'
          }}[category.id] || '📦';
          
          categoryDiv.innerHTML = `
            <h3>${{icon}} ${{category.name}}</h3>
            ${{categorySkills.map(skill => `
              <div class="skill-item" onclick="showSkillDetail('${{skill.name}}')">
                <div class="skill-item-header">
                  <span class="skill-name">${{skill.name}}</span>
                  <span class="skill-level">${{'★'.repeat(skill.level) + '☆'.repeat(5 - skill.level)}}</span>
                </div>
                <div class="skill-years">${{skill.years}}年の経験</div>
                ${{skill.tags && skill.tags.length > 0 ? `
                  <div class="skill-tags">
                    ${{skill.tags.map(tag => `<span class="tag">${{tag}}</span>`).join('')}}
                  </div>
                ` : ''}}
              </div>
            `).join('')}}
          `;
          
          container.appendChild(categoryDiv);
        }});
      }}
    }}
    
    // すべてのスキルを表示
    function renderAllSkills() {{
      const container = document.getElementById('all-skills');
      container.innerHTML = '';
      
      SKILL_CATEGORIES.forEach(category => {{
        const categorySkills = skillMapData.skills.filter(s => s.category === category.id);
        
        if (categorySkills.length === 0) return;
        
        const categoryDiv = document.createElement('div');
        categoryDiv.className = 'skill-category';
        categoryDiv.dataset.category = category.id;
        
        const icon = {{
          'プログラミング言語': '💻',
          'フレームワーク・ライブラリ': '🎨',
          'ツール・その他': '🔧',
          'クラウド・インフラ': '☁️',
          'ソフトスキル': '🤝',
          '言語能力': '🌐'
        }}[category.id] || '📦';
        
        categoryDiv.innerHTML = `
          <h3>${{icon}} ${{category.name}}</h3>
          ${{categorySkills.map(skill => `
            <div class="skill-item" onclick="showSkillDetail('${{skill.name}}')">
              <div class="skill-item-header">
                <span class="skill-name">${{skill.name}}</span>
                <span class="skill-level">${{'★'.repeat(skill.level) + '☆'.repeat(5 - skill.level)}}</span>
              </div>
              <div class="skill-years">${{skill.years}}年の経験</div>
              ${{skill.tags && skill.tags.length > 0 ? `
                <div class="skill-tags">
                  ${{skill.tags.map(tag => `<span class="tag">${{tag}}</span>`).join('')}}
                </div>
              ` : ''}}
            </div>
          `).join('')}}
        `;
        
        container.appendChild(categoryDiv);
      }});
    }}
    
    // 経験タイムラインを表示（時系列順）
    function renderExperiences() {{
      const container = document.getElementById('experience-timeline');
      container.innerHTML = '';
      
      // 経験を時系列順（新しい順）にソート
      const sortedExperiences = [...skillMapData.experiences].sort((a, b) => {{
        // periodStartを比較（降順 - 新しい順）
        const dateA = a.periodStart || '0000-00';
        const dateB = b.periodStart || '0000-00';
        return dateA.localeCompare(dateB);
      }});
      
      sortedExperiences.forEach(exp => {{
        const expDiv = document.createElement('div');
        expDiv.className = 'experience-item';
        
        // 期間のフォーマット処理
        let periodDisplay = '';
        if (exp.periodStart && exp.periodEnd) {{
          // 両方ある場合
          const start = formatPeriod(exp.periodStart);
          const end = exp.periodEnd === 'present' ? '現在' : formatPeriod(exp.periodEnd);
          periodDisplay = `${{start}} - ${{end}}`;
        }} else if (exp.periodStart) {{
          // 開始日のみ
          periodDisplay = formatPeriod(exp.periodStart);
        }} else {{
          periodDisplay = '期間未設定';
        }}
        
        expDiv.innerHTML = `
          <div class="experience-header">
            <div class="experience-title">${{exp.experienceType}}</div>
            <div class="experience-period">${{periodDisplay}}</div>
          </div>
          <div class="experience-organization">${{exp.title}}</div>
          <div class="experience-description">
            ${{exp.description}}
          </div>
          ${{exp.tags && exp.tags.length > 0 ? `
            <div class="skill-tags">
              ${{exp.tags.map(tag => `<span class="tag">${{tag}}</span>`).join('')}}
            </div>
          ` : ''}}
        `;
        
        container.appendChild(expDiv);
      }});
    }}
    
    // 期間フォーマット関数（YYYY-MM -> YYYY/MM形式）
    function formatPeriod(period) {{
      if (!period) return '';
      // YYYY-MM形式をYYYY/MM形式に変換
      return period.replace('-', '/');
    }}
    
    // スキルでフィルタリング
    function filterSkills(categoryId) {{
      // ボタンのアクティブ状態更新
      document.querySelectorAll('.filter-btn').forEach(btn => {{
        btn.classList.remove('active');
      }});
      event.target.classList.add('active');
      
      // カテゴリの表示/非表示
      const categories = document.querySelectorAll('#all-skills .skill-category');
      categories.forEach(cat => {{
        if (categoryId === 'all' || cat.dataset.category === categoryId) {{
          cat.style.display = 'block';
          // アニメーション
          cat.style.animation = 'fadeIn 0.5s';
        }} else {{
          cat.style.display = 'none';
        }}
      }});
    }}
    
    // スキル詳細モーダル表示
    function showSkillDetail(skillName) {{
      const skill = skillMapData.skills.find(s => s.name === skillName);
      if (!skill) return;
      
      // 関連する経験を検索（スキル名またはスキルのタグが経験のタグに含まれるもの）
      const relatedExperiences = skillMapData.experiences.filter(exp => {{
        return exp.tags && exp.tags.some(tag => 
          tag.toLowerCase() === skill.name.toLowerCase() ||
          (skill.tags && skill.tags.some(skillTag => skillTag.toLowerCase() === tag.toLowerCase()))
        );
      }});
      
      const modal = document.getElementById('skill-modal');
      const modalBody = document.getElementById('modal-body');
      
      modalBody.innerHTML = `
        <h2 style="color: #2988BC; margin-bottom: 10px;">${{skill.name}}</h2>
        <div style="display: flex; align-items: center; gap: 20px; margin-bottom: 20px;">
          <div>
            <div style="color: #ffc107; font-size: 24px; margin-bottom: 5px;">
              ${{ '★'.repeat(skill.level) + '☆'.repeat(5 - skill.level) }}
            </div>
            <div style="color: #666;">レベル ${{skill.level}}/5</div>
          </div>
          <div>
            <div style="font-size: 24px; font-weight: bold; color: #2988BC;">${{skill.years}}</div>
            <div style="color: #666;">年の経験</div>
          </div>
        </div>
        
        ${{skill.tags && skill.tags.length > 0 ? `
          <div style="margin-bottom: 20px;">
            <h4 style="color: #333; margin-bottom: 10px;">タグ</h4>
            <div class="skill-tags">
              ${{skill.tags.map(tag => `<span class="tag">${{tag}}</span>`).join('')}}
            </div>
          </div>
        ` : ''}}
        
        ${{relatedExperiences.length > 0 ? `
          <div style="margin-bottom: 20px;">
            <h4 style="color: #333; margin-bottom: 10px;">関連する経験</h4>
            ${{relatedExperiences.map(exp => {{
              // 期間のフォーマット
              let periodDisplay = '';
              if (exp.periodStart && exp.periodEnd) {{
                const start = formatPeriod(exp.periodStart);
                const end = exp.periodEnd === 'present' ? '現在' : formatPeriod(exp.periodEnd);
                periodDisplay = `${{start}} - ${{end}}`;
              }} else if (exp.periodStart) {{
                periodDisplay = formatPeriod(exp.periodStart);
              }}
              
              return `
                <div style="background: #f8f9fa; padding: 15px; border-radius: 10px; margin-bottom: 12px; border-left: 4px solid #2988BC;">
                  <div style="display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 8px; flex-wrap: wrap; gap: 10px;">
                    <div style="font-weight: 600; color: #333;">${{exp.title}}</div>
                    <div style="background: #2988BC; color: white; padding: 4px 12px; border-radius: 15px; font-size: 12px;">
                      ${{periodDisplay}}
                    </div>
                  </div>
                  <div style="font-size: 14px; color: #2988BC; margin-bottom: 8px;">${{exp.experienceType}}</div>
                  <div style="font-size: 14px; color: #666; line-height: 1.6;">${{exp.description}}</div>
                </div>
              `;
            }}).join('')}}
          </div>
        ` : ''}}
        
        <div style="background: #f8f9fa; padding: 15px; border-radius: 10px; border-left: 4px solid #2988BC;">
          <div style="font-size: 14px; color: #666;">
            カテゴリ: <strong>${{SKILL_CATEGORIES.find(c => c.id === skill.category).name}}</strong>
          </div>
        </div>
      `;
      
      modal.classList.add('show');
    }}
    
    // モーダルを閉じる
    function closeModal() {{
      const modal = document.getElementById('skill-modal');
      modal.classList.remove('show');
    }}
    
    // モーダル外クリックで閉じる
    document.getElementById('skill-modal').addEventListener('click', function(e) {{
      if (e.target === this) {{
        closeModal();
      }}
    }});
    
    // ESCキーでモーダルを閉じる
    document.addEventListener('keydown', function(e) {{
      if (e.key === 'Escape') {{
        closeModal();
      }}
    }});
    
    // 初期化
    document.addEventListener('DOMContentLoaded', function() {{
      try {{
        console.log('SkillMap data:', skillMapData);
        console.log('Skills:', skillMapData.skills);
        console.log('Experiences:', skillMapData.experiences);
        
        // 経験の期間情報をログ出力
        if (skillMapData.experiences && skillMapData.experiences.length > 0) {{
          console.log('Experience periods:');
          skillMapData.experiences.forEach((exp, idx) => {{
            console.log(`  [${{idx}}] ${{exp.title}}: ${{exp.periodStart}} - ${{exp.periodEnd}}`);
          }});
        }}
        
        // レーダーチャートを描画
        drawRadarChart();
        
        // トップスキルを表示
        renderTopSkills();
        
        // 経験タイムラインを初期描画（印刷用）
        renderExperiences();
        
        console.log('Initial rendering completed');
      }} catch (error) {{
        console.error('Error during initialization:', error);
      }}
      
      // 印刷用にすべてのタブを表示
      window.addEventListener('beforeprint', function() {{
        // すべてのタブコンテンツをレンダリング
        renderAllSkills();
        renderExperiences();
        
        document.querySelectorAll('.tab-content').forEach(content => {{
          content.classList.add('active');
        }});
      }});
      
      window.addEventListener('afterprint', function() {{
        document.querySelectorAll('.tab-content').forEach(content => {{
          content.classList.remove('active');
        }});
        document.getElementById('tab-overview').classList.add('active');
      }});
    }});
  </script>
</body>
</html>'''
        
        return html_template
