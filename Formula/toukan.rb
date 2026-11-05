class Toukan < Formula
  desc "Markdown → Notion sync CLI"
  homepage "https://clevique.app/en/products/toukan/"
  url "https://github.com/bon-clevique/homebrew-tap/releases/download/cli-v2.4.0/toukan-v2.4.0-darwin-arm64.tar.gz"
  version "2.4.0"
  sha256 "49e18461fa0c6d11b6b645b3b3d9c9f3cdb8a62d849e8b7495dd60a11ae3b880"
  license "MIT"

  depends_on arch: :arm64
  depends_on macos: :golden_gate

  def install
    bin.install "toukan"
    (share/"toukan").install "toukan-claude.md"
    (share/"toukan/skills").install "toukan-sync"

    output = Utils.safe_popen_read(bin/"toukan", "--generate-completion-script", "zsh")
    (zsh_completion/"_toukan").write output
    output = Utils.safe_popen_read(bin/"toukan", "--generate-completion-script", "bash")
    (bash_completion/"toukan").write output
    output = Utils.safe_popen_read(bin/"toukan", "--generate-completion-script", "fish")
    (fish_completion/"toukan.fish").write output
  end

  test do
    assert_match "Markdown", shell_output("#{bin}/toukan --help")
    assert_match version.to_s, shell_output("#{bin}/toukan --version")
    assert_path_exists share/"toukan/skills/toukan-sync/SKILL.md"
    assert_path_exists share/"toukan/skills/toukan-sync/references/runbook.md"
  end
end
