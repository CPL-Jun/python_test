@echo off
REM === Git 自動コミット＆プッシュ ===
REM 置き場所：このファイルはリポジトリ直下に置いてください

REM 実行場所をこのバッチのあるフォルダに変更
cd /d "%~dp0"

REM Git 管理下か確認
git rev-parse --is-inside-work-tree 1>nul 2>nul
if errorlevel 1 (
  echo このフォルダは Git 管理されていません。
  echo 初回は以下の順で設定してください：
  echo   git init ^&^& git branch -M main
  echo   git remote add origin https://github.com/ユーザー名/リポジトリ名.git
  pause
  exit /b 1
)

REM 現在のブランチ名を取得（取得できない場合は main とする）
for /f "delims=" %%b in ('git symbolic-ref --short HEAD 2^>nul') do set "BRANCH=%%b"
if not defined BRANCH set "BRANCH=main"

echo.
set /p MSG=コミットメッセージを入力してください（空なら自動文言）: 
if "%MSG%"=="" set "MSG=auto commit: %DATE% %TIME%"

echo.
echo === 変更を追加中...
git add -A

echo.
echo === コミット中...
git commit -m "%MSG%"
if errorlevel 1 (
  echo 変更がないためコミットされませんでした。
  goto maybe_push
)

:maybe_push
REM リモート origin の有無を確認
git remote | findstr /i "^origin$" >nul
if errorlevel 1 (
  echo.
  echo リモート "origin" が未設定です。初回のみ下記を実行してください：
  echo   git remote add origin https://github.com/ユーザー名/リポジトリ名.git
  pause
  exit /b 1
)

echo.
echo === プッシュ中 (origin %BRANCH%)...
git push -u origin %BRANCH%
if errorlevel 1 (
  echo プッシュに失敗しました。エラーメッセージをご確認ください。
  pause
  exit /b 1
)

echo.
echo 完了しました。
pause
