class SalonModel {
  const SalonModel({
    required this.id,
    required this.name,
    this.phone,
    this.email,
    this.instagram,
    this.tiktok,
    this.facebook,
    this.location,
    this.logoUrl,
    required this.subscriptionPlan,
  });

  factory SalonModel.fromJson(Map<String, dynamic> json) {
    return SalonModel(
      id: json['id']?.toString() ?? '',
      name: json['name']?.toString() ?? '',
      phone: json['phone']?.toString(),
      email: json['email']?.toString(),
      instagram: json['instagram']?.toString(),
      tiktok: json['tiktok']?.toString(),
      facebook: json['facebook']?.toString(),
      location: json['location']?.toString(),
      logoUrl: json['logo_url']?.toString(),
      subscriptionPlan: json['subscription_plan']?.toString() ?? 'free',
    );
  }

  final String id;
  final String name;
  final String? phone;
  final String? email;
  final String? instagram;
  final String? tiktok;
  final String? facebook;
  final String? location;
  final String? logoUrl;
  final String subscriptionPlan;

  Map<String, dynamic> toJson() {
    return {
      'id': id,
      'name': name,
      'phone': phone,
      'email': email,
      'instagram': instagram,
      'tiktok': tiktok,
      'facebook': facebook,
      'location': location,
      'logo_url': logoUrl,
      'subscription_plan': subscriptionPlan,
    };
  }

  SalonModel copyWith({
    String? id,
    String? name,
    String? phone,
    String? email,
    String? instagram,
    String? tiktok,
    String? facebook,
    String? location,
    String? logoUrl,
    String? subscriptionPlan,
  }) {
    return SalonModel(
      id: id ?? this.id,
      name: name ?? this.name,
      phone: phone ?? this.phone,
      email: email ?? this.email,
      instagram: instagram ?? this.instagram,
      tiktok: tiktok ?? this.tiktok,
      facebook: facebook ?? this.facebook,
      location: location ?? this.location,
      logoUrl: logoUrl ?? this.logoUrl,
      subscriptionPlan: subscriptionPlan ?? this.subscriptionPlan,
    );
  }

  @override
  String toString() {
    return 'SalonModel(id: $id, name: $name)';
  }

  @override
  bool operator ==(Object other) =>
      identical(this, other) ||
      other is SalonModel &&
          runtimeType == other.runtimeType &&
          id == other.id;

  @override
  int get hashCode => id.hashCode;
}
