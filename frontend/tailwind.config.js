/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./src/**/*.{js,jsx,ts,tsx}",
  ],
  theme: {
    extend: {
      fontFamily: {
        sans: ['"Noto Sans JP"', 'sans-serif'],
      },
      colors: {
        // プライマリーカラー（メインアクション）
        // #2988BC - 次へ、完了、メインCTA、ヘッダー/フッター
        primary: {
          50: '#e6f3f9',
          100: '#c0e3f0',
          200: '#96d1e6',
          300: '#6cbfdc',
          400: '#4da4cf',
          500: '#2988BC',
          600: '#2479ad',
          700: '#1f679c',
          800: '#1a558b',
          900: '#123670',
        },
        // セカンダリーカラー（追加・成功アクション）
        // #2988BC - 追加、成功状態、ポジティブなアクション（Primaryと同色）
        secondary: {
          50: '#e6f3f9',
          100: '#c0e3f0',
          200: '#96d1e6',
          300: '#6cbfdc',
          400: '#4da4cf',
          500: '#2988BC',
          600: '#2479ad',
          700: '#1f679c',
          800: '#1a558b',
          900: '#123670',
        },
        // アクセントカラー（特殊機能）
        // #ED8C72 - キャプチャ、特別な機能、アクセント要素
        accent: {
          50: '#fef4f1',
          100: '#fce3dc',
          200: '#fac7bc',
          300: '#f7ab9c',
          400: '#f59b87',
          500: '#ED8C72',
          600: '#e87a60',
          700: '#e26549',
          800: '#dc5032',
          900: '#d33411',
        },
        // 背景カラー
        // #F4EADE - ページ全体の背景
        background: {
          DEFAULT: '#F4EADE',
          lighter: '#fcf6f0',  // 極薄（lighterより明るく調整）
          light: '#F4EADE',    // lightを元のDEFAULT値に変更
          dark: '#f2e7db',     // 濃い（薄めに調整）
          darker: '#e8dccf',   // より濃い
        },
      },
    },
  },
  plugins: [],
}

