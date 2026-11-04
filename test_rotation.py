#!/usr/bin/env python3
"""
真實多帳號輪替驗證測試 (Real Multi-Account Rotation Verification)
"""

import sys
from account_manager import AccountManager

def run_real_rotation_test():
    mgr = AccountManager()
    accounts = mgr.list_accounts()

    print("=" * 65)
    print("🚀 [三帳號真實輪替測試] agy CLI macOS Keychain 原生架構")
    print("=" * 65)
    print(f"已登錄帳號清單:")
    for alias, email in accounts:
        print(f"  - {alias}: {email}")
    print(f"當前作用中別名: [{mgr.get_current_profile()}]\n")

    if len(accounts) < 2:
        print("❌ 至少需要 2 個已保存的真實帳號才能測試輪替！")
        return False

    # 依序輪流測試每個帳號
    for alias, expected_email in accounts:
        print(f"--- 測試切換至 [{alias}] ({expected_email}) ---")
        mgr.switch_to(alias)
        ok = mgr.test_active_account(model="gemini-3.8-flash-high")
        if not ok:
            print(f"❌ [{alias}] 測試失敗！")
            return False
        print()

    print("=" * 65)
    print("🎉 [驗收通過] 所有帳號切換與連線 100% 成功，完全無需人工介入！")
    print("=" * 65)
    return True

if __name__ == "__main__":
    success = run_real_rotation_test()
    sys.exit(0 if success else 1)
