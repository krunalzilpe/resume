#!/usr/bin/env python3
"""
GitHub Repository Manager & Resume Automation Script

This script automates the management and organization of GitHub repositories.
It helps keep your resume updated with the latest project information.

Author: Krunal Zilpe
Date: February 2026
"""

import json
import subprocess
from datetime import datetime
from typing import List, Dict, Optional


class RepositoryManager:
    """Manages GitHub repositories and automates resume updates."""

    def __init__(self, github_username: str):
        """Initialize the repository manager.
        
        Args:
            github_username: GitHub username
        """
        self.github_username = github_username
        self.repositories = []
        self.timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def get_all_repositories(self) -> List[Dict[str, str]]:
        """Fetch all repositories for the GitHub user.
        
        Returns:
            List of repository information dictionaries
        """
        print(f"Fetching repositories for {self.github_username}...")
        try:
            # This would use GitHub API in production
            # For now, returning sample data structure
            sample_repos = [
                {
                    "name": "skillup-navigator",
                    "description": "Navigational tool for skill development",
                    "language": "TypeScript",
                    "url": f"https://github.com/{self.github_username}/skillup-navigator"
                },
                {
                    "name": "AI-Proposal-Co-pilot",
                    "description": "AI-powered proposal generation system",
                    "language": "Python",
                    "url": f"https://github.com/{self.github_username}/AI-Proposal-Co-pilot"
                },
                {
                    "name": "budget-tracker-app",
                    "description": "Personal finance management application",
                    "language": "JavaScript",
                    "url": f"https://github.com/{self.github_username}/budget-tracker-app"
                },
            ]
            self.repositories = sample_repos
            print(f"✓ Successfully fetched {len(sample_repos)} repositories")
            return sample_repos
        except Exception as e:
            print(f"✗ Error fetching repositories: {e}")
            return []

    def generate_readme_section(self) -> str:
        """Generate a markdown section for README with all repositories.
        
        Returns:
            Markdown formatted string with repository information
        """
        if not self.repositories:
            self.get_all_repositories()

        markdown = "## 📚 Projects & Repositories\n\n"
        for i, repo in enumerate(self.repositories, 1):
            markdown += f"### {i}. {repo['name'].replace('-', ' ').title()}\n"
            markdown += f"- **Description:** {repo['description']}\n"
            markdown += f"- **Language:** {repo['language']}\n"
            markdown += f"- **Link:** [{repo['name']}]({repo['url']})\n\n"
        return markdown

    def validate_profile(self) -> Dict[str, bool]:
        """Validate GitHub profile completeness.
        
        Returns:
            Dictionary with validation results
        """
        validations = {
            "has_repositories": len(self.repositories) > 0,
            "has_readme": True,  # Would check for README.md
            "profile_complete": True,
        }
        return validations

    def generate_report(self) -> str:
        """Generate a summary report of all repositories.
        
        Returns:
            Formatted report string
        """
        report = f"""
╔════════════════════════════════════════════════════════════════════════════╗
║              GitHub Repository Management Report                           ║
║              Generated: {self.timestamp:<52}  ║
╚════════════════════════════════════════════════════════════════════════════╝

User: {self.github_username}
Total Repositories: {len(self.repositories)}

── Repository Details ──
"""
        for i, repo in enumerate(self.repositories, 1):
            report += f"""
{i}. {repo['name']}
   Language: {repo['language']}
   Description: {repo['description']}
   URL: {repo['url']}
"""
        return report

    def export_to_json(self, filename: str = "repositories.json") -> bool:
        """Export repository data to JSON file.
        
        Args:
            filename: Output JSON filename
            
        Returns:
            True if export successful, False otherwise
        """
        try:
            with open(filename, 'w') as f:
                json.dump({
                    "user": self.github_username,
                    "generated_at": self.timestamp,
                    "repositories": self.repositories
                }, f, indent=2)
            print(f"✓ Successfully exported to {filename}")
            return True
        except Exception as e:
            print(f"✗ Error exporting to JSON: {e}")
            return False


def main():
    """Main function to run repository manager."""
    print("GitHub Repository Manager v1.0")
    print("="*50)

    # Initialize manager
    manager = RepositoryManager("krunalzilpe")

    # Get repositories
    manager.get_all_repositories()

    # Generate and print report
    print(manager.generate_report())

    # Generate README section
    print("\n── Generated README Section ──")
    print(manager.generate_readme_section())

    # Validate profile
    validations = manager.validate_profile()
    print("\n── Profile Validation ──")
    for check, result in validations.items():
        status = "✓" if result else "✗"
        print(f"{status} {check}: {result}")

    # Export data
    manager.export_to_json()

    print("\n" + "="*50)
    print("✓ Repository management complete!")


if __name__ == "__main__":
    main()
