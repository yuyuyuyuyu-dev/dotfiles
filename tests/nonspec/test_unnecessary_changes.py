def test_changes_nothing_on_android_but_the_files_it_deploys(deploy_to_a_fresh_machine):
    # Act
    changes = deploy_to_a_fresh_machine(platform="android")

    # Assert
    assert changes == {
        "C /home",
        "A /home/fresh",
        "A /home/fresh/.bash_profile",
        "A /home/fresh/.bashrc",
        "A /home/fresh/.gitconfig",
        "A /home/fresh/.vimrc",
    }
