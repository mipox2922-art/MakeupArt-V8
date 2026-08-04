import 'package:flutter_secure_storage/flutter_secure_storage.dart';

import '../config/app_config.dart';

class TokenStorage {
  TokenStorage() : _storage = const FlutterSecureStorage();

  final FlutterSecureStorage _storage;

  // ===========================
  // Save Tokens
  // ===========================

  Future<void> saveTokens({
    required String accessToken,
    required String refreshToken,
  }) async {
    await Future.wait([
      _storage.write(
        key: AppConfig.accessTokenKey,
        value: accessToken,
      ),
      _storage.write(
        key: AppConfig.refreshTokenKey,
        value: refreshToken,
      ),
    ]);
  }

  // ===========================
  // Read Tokens
  // ===========================

  Future<String?> getAccessToken() async {
    return _storage.read(
      key: AppConfig.accessTokenKey,
    );
  }

  Future<String?> getRefreshToken() async {
    return _storage.read(
      key: AppConfig.refreshTokenKey,
    );
  }

  // ===========================
  // User Cache
  // ===========================

  Future<void> saveUser(String json) async {
    await _storage.write(
      key: AppConfig.userKey,
      value: json,
    );
  }

  Future<String?> getUser() async {
    return _storage.read(
      key: AppConfig.userKey,
    );
  }

  Future<void> saveSalon(String json) async {
    await _storage.write(
      key: AppConfig.salonKey,
      value: json,
    );
  }

  Future<String?> getSalon() async {
    return _storage.read(
      key: AppConfig.salonKey,
    );
  }

  // ===========================
  // Session
  // ===========================

  Future<bool> isLoggedIn() async {
    final token = await getAccessToken();
    return token != null && token.isNotEmpty;
  }

  // Kwa compatibility na code ya zamani
  Future<bool> hasValidSession() => isLoggedIn();

  // ===========================
  // Logout
  // ===========================

  Future<void> clearTokens() async {
    await Future.wait([
      _storage.delete(key: AppConfig.accessTokenKey),
      _storage.delete(key: AppConfig.refreshTokenKey),
    ]);
  }

  Future<void> clearAll() async {
    await _storage.deleteAll();
  }
}
