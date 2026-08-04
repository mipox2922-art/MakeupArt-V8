import 'package:flutter/foundation.dart';

class AppConfig {
  AppConfig._();

  // ===========================
  // App
  // ===========================
  static const String appName = 'MakeupArt V8';
  static const String appVersion = '8.0.0';

  // ===========================
  // API
  // ===========================
  static const String apiBaseUrl = String.fromEnvironment(
    'API_BASE_URL',
    defaultValue: kDebugMode
        ? 'http://10.0.2.2:8000/api/v1'
        : 'https://api.makeupart.com/api/v1',
  );

  // ===========================
  // Timeouts
  // ===========================
  static const Duration connectTimeout = Duration(seconds: 15);
  static const Duration receiveTimeout = Duration(seconds: 20);
  static const Duration sendTimeout = Duration(seconds: 30);

  // ===========================
  // Authentication
  // ===========================
  static const String loginEndpoint = '/auth/login';
  static const String registerEndpoint = '/auth/register';
  static const String refreshEndpoint = '/auth/refresh';
  static const String profileEndpoint = '/auth/me';

  // ===========================
  // Secure Storage Keys
  // ===========================
  static const String accessTokenKey = 'makeupart_access_token';
  static const String refreshTokenKey = 'makeupart_refresh_token';
  static const String userKey = 'makeupart_user';
  static const String salonKey = 'makeupart_salon';
}
