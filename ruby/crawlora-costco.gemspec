require_relative "lib/crawlora/costco/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-costco"
  spec.version = Crawlora::Costco::VERSION
  spec.summary = "Costco API client for Crawlora (6 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Costco API. Access product search, category discovery, product details, delivery estimates, reviews, and warehouse locations. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=costco-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-costco", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-costco/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
